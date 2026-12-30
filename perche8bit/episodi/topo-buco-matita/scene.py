"""Un topo entra da un buco largo come una matita. Esempio completo di Short con i nuovi strumenti."""
from base import *
MUSICA = [('furtivo', 's1', 's7'), ('festa', 's7', 's9'), ('lavori', 's9', 's12'), ('furtivo', 's12', None)]
BRANI_MIEI = {
 'festa': dict(accordi='C Am F G C Am G C', voci=[('G5:1 E5:1 G5:1 C6:3|B5:1 A5:1 G5:1 E5:3|F5:1 A5:1 C6:1 A5:3|G5:1 B5:1 D6:1 B5:3|C6:1 G5:1 E5:1 C6:3|A5:1 E5:1 C5:1 A5:3|B5:1 G5:1 D5:1 G5:3|C6:3 -:3', .085, .25, 'p')], bat=.032, modo='x'),
 'lavori': dict(accordi='Dm Dm Gm A Dm Bb A Dm', voci=[('D5:2 F5:1 A5:2 F5:1|D5:1 E5:1 F5:1 D5:3|G5:2 Bb5:1 G5:3|E5:1 C#5:1 E5:1 A5:3|D5:2 F5:1 A5:2 F5:1|F5:1 D5:1 F5:1 Bb5:3|A5:1 G5:1 E5:1 C#5:3|D5:4 -:2', .08, .125, 'p')], bat=.03, modo='x')}
_s6 = fr('s6')[0]; MUTI = [('s6', _s6[1][1] - .45, fr('s6')[1])]
G = 236                                   # pavimento
PEL, PEL_L, PEL_D = (150, 128, 122), (182, 160, 150), (112, 92, 92); ROSA = (236, 160, 160); INT = (255, 226, 160)
# ------------------------------------------------------------------ il topo, disegnato a colonne: puo' stringersi dentro un foro
_pu = [0, .04, .10, .17, .25, .32, .44, .60, .78, .92, 1]; _pt = [1.5, 3, 6, 8.6, 8.2, 8.8, 11, 14, 15.5, 11, 3]
def topo(im, nx, base, s=1.0, foro=None, t=0, cam=False, raggi=False, col=(PEL, PEL_L, PEL_D), occhio=True, orecchie=1.0, coda=1.0):
    """nx = naso (guarda a destra), base = pavimento, foro = (x0, x1, centro y, raggio)"""
    d = ImageDraw.Draw(im); L = int(92 * s); C, CL, CD = col; top = {}; P1 = {}
    for k in range(L + 1):
        u = k / L; x = int(nx - k); th = np.interp(u, _pu, _pt) * s; yc = base - 4 * s - (max(th, 10 * s) if u < .3 else th); q = 0
        if foro:
            x0, x1, fy, r = foro; dist = 0 if x0 <= x <= x1 else (x0 - x if x < x0 else x - x1); lim = r - 1 + dist * .9; q = max(0, 1 - dist / 14)
            if th > lim: th = lim
            yc = yc * (1 - q) + fy * q
        P1[k] = (x, yc, th, q)
    # coda
    x, y, th, q = P1[L]; px, py = x, y
    for j in range(int(64 * s * coda)):
        v = j / (64 * s); xx = x - j; yy = y + (base - 3 - y) * ease(v * 3) * (1 - q) + math.sin(v * 7 - t * 5) * 3 * s * v
        if foro and foro[0] <= xx <= foro[1]: yy = min(max(yy, foro[2] - foro[3] + 2), foro[2] + foro[3] - 2)
        d.line((px, py, xx, yy), fill=(170, 170, 210) if raggi else ROSA, width=2 if v < .6 else 1); px, py = xx, yy
    def zampa(u, f):
        x, yc, th, q = P1[int(u * L)]
        if q > .35: return
        sw = round(math.sin(t * 16 + f) * 3 * s) if cam else 0; y0 = yc + th - 2; c = (190, 200, 240) if raggi else CD
        d.line((x, y0, x + sw, base - 1), fill=c, width=max(2, int(3 * s))); d.line((x + sw, base - 1, x + sw + 3 * s, base - 1), fill=c if raggi else ROSA, width=2)
    for u, f in ((.40, 0), (.80, 2.2)): zampa(u, f)
    fondo = (30, 44, 104) if raggi else None
    for k in range(L, -1, -1):
        x, yc, th, q = P1[k]; a, b = int(round(yc - th)), int(round(yc + th))
        if raggi: d.line((x, a, x, b), fill=fondo); d.point((x, a), fill=(90, 120, 210)); d.point((x, b), fill=(90, 120, 210))
        else: d.line((x, a, x, b), fill=C); d.line((x, a, x, a + max(1, int(th * .4))), fill=CL if k % 5 else C); d.line((x, b - int(th * .5), x, b), fill=CD if k % 4 else C); d.point((x, a), fill=NERO); d.point((x, b), fill=NERO)
    for u, f in ((.34, 3.1), (.74, 5.2)): zampa(u, f)
    X = lambda u: P1[int(u * L)]
    if raggi:
        o = (226, 236, 255); hx, hy, ht, _ = X(.13); d.ellipse((hx - 9 * s, hy - ht, hx + 7 * s, hy + ht * .8), outline=o, fill=(120, 140, 210)); d.line((hx + 4 * s, hy + ht * .5, nx - 2, hy + 1), fill=o)
        for k in range(int(.25 * L), int(.97 * L), 3): x, yc, th, q = P1[k]; d.rectangle((x, yc - th * .45, x + 1, yc - th * .45 + 1), fill=o)
        for k in range(int(.38 * L), int(.63 * L), max(3, int(3.4 * s))):
            x, yc, th, q = P1[k]; d.line((x, yc - th * .4, x - 3 * q * 2 - 1, yc + th * .15), fill=o); d.line((x - 3 * q * 2 - 1, yc + th * .15, x + 2, yc + th * .75), fill=o)
        x, yc, th, q = X(.8); d.ellipse((x - 4 * s, yc - th * .3, x + 4 * s, yc + th * .2), outline=o)
    else:
        ex, ey, eth, eq = X(.21); r = 6 * s * orecchie * (1 - .75 * eq)
        if r > 1: d.ellipse((ex - r - 2, ey - eth - r * 1.2, ex + r - 2, ey - eth + r * .8), fill=CD, outline=NERO); d.ellipse((ex - r * .55 - 2, ey - eth - r * .75, ex + r * .55 - 2, ey - eth + r * .45), fill=ROSA)
        if occhio: ox, oy, _, _ = X(.115); k = max(1, int(1.6 * s)); d.rectangle((ox - k, oy - 2 * s - k, ox + k, oy - 2 * s + k), fill=NERO); d.point((ox + k - 1, oy - 2 * s - k + 1), fill=BIANCO)
        bx, by, _, _ = X(.03); d.rectangle((nx - 1, by - 1, nx + 1, by + 1), fill=(210, 90, 110))
        for j, a in enumerate((-.5, 0, .5)): w = math.sin(t * 18 + j) * 1.5; d.line((bx - 3 * s, by + j, bx + 5 * s, by + a * 9 * s + w), fill=BIANCO)
    return P1
def occhi(d, x, y, t, r=2, c=GIALLO, g=8):
    if (t * .55) % 1 < .93:
        for s in (-1, 1): xx = x + s * g / 2; d.rectangle((xx - r, y - r, xx + r, y + r), fill=c); d.rectangle((xx - r + 1 + round(math.sin(t * 1.6)), y - r + 1, xx + 1 + round(math.sin(t * 1.6)), y + r - 1), fill=NERO)
    else:
        for s in (-1, 1): xx = x + s * g / 2; d.line((xx - r, y, xx + r, y), fill=c)
# ------------------------------------------------------------------ ambienti
def tappezzeria(d, y0, y1, c=(108, 132, 120), c2=(126, 150, 136), x0=0, x1=W):
    d.rectangle((x0, y0, x1, y1), fill=c)
    for x in range(x0 - x0 % 20, x1, 20):
        for y in range(y0, y1, 18): xx = x + (y // 18 % 2) * 10; d.line((xx, y + 3, xx + 4, y + 7), fill=c2); d.line((xx + 4, y + 7, xx + 8, y + 3), fill=c2); d.point((xx + 4, y + 11), fill=c2)
def battiscopa(d, y, h=34): d.rectangle((0, y, W, y + h), fill=(206, 180, 146)); d.rectangle((0, y, W, y + 3), fill=(236, 214, 180)); d.line((0, y + 6, W, y + 6), fill=(170, 140, 108)); d.rectangle((0, y + h - 2, W, y + h), fill=(150, 118, 90))
def parquet(d, y, y1=H):
    d.rectangle((0, y, W, y1), fill=(140, 92, 62))
    for i, yy in enumerate(range(y, y1, 9)):
        d.line((0, yy, W, yy), fill=(104, 64, 46))
        for x in range((i * 37) % 60, W, 60): d.line((x, yy, x, yy + 9), fill=(104, 64, 46))
        for x in range((i * 23) % 41, W, 41): d.line((x, yy + 4, x + 12, yy + 4), fill=(162, 110, 74))
def matita(im, x, y, L=120, r=8, ang=0):
    """matita orizzontale, punta a sinistra in (x, y)"""
    q = Image.new('RGBA', (L, r * 2 + 1)); d = ImageDraw.Draw(q); pt = int(r * 2.2)
    d.rectangle((pt, 0, L - 18, 2 * r), fill=(240, 188, 60)); d.rectangle((pt, 0, L - 18, r // 2), fill=(255, 222, 120)); d.rectangle((pt, 2 * r - r // 2, L - 18, 2 * r), fill=(196, 138, 40)); d.line((pt, r - 2, L - 18, r - 2), fill=(214, 160, 48)); d.line((pt, r + 3, L - 18, r + 3), fill=(214, 160, 48))
    d.polygon([(0, r), (pt, 0), (pt, 2 * r)], fill=(236, 206, 160)); d.polygon([(0, r), (pt // 3, r - r // 3), (pt // 3, r + r // 3)], fill=NERO); d.rectangle((L - 18, 0, L - 11, 2 * r), fill=GRIGIO); d.rectangle((L - 11, 1, L - 1, 2 * r - 1), fill=ROSA); d.line((pt, 0, L - 2, 0), fill=NERO); d.line((pt, 2 * r, L - 2, 2 * r), fill=NERO); d.line((0, r, pt, 0), fill=NERO); d.line((0, r, pt, 2 * r), fill=NERO)
    if ang: q = q.rotate(ang, Image.NEAREST, expand=True)
    paste(im, q, x, y - q.height // 2); return q
def foro(d, x, y, r): d.ellipse((x - r - 2, y - r - 2, x + r + 2, y + r + 2), fill=(120, 92, 74)); d.ellipse((x - r, y - r, x + r, y + r), fill=(14, 10, 18))
MATT = Image.new('RGB', (60, 330), (150, 74, 62)); _d = ImageDraw.Draw(MATT)
for _i, _y in enumerate(range(0, 330, 11)):
    _d.line((0, _y, 60, _y), fill=(196, 176, 160))
    for _x in range((_i % 2) * 12, 60, 24): _d.line((_x, _y, _x, _y + 11), fill=(196, 176, 160)); _d.line((_x + 3, _y + 3, _x + 14, _y + 3), fill=(172, 92, 76))
def cucina(im, d, x0, luce=1.0):
    d.rectangle((x0, 92, W, G), fill=(238, 206, 150))
    for y in range(150, G, 12):
        for x in range(x0, W, 12): d.rectangle((x, y, x + 10, y + 10), fill=(250, 240, 220) if (x // 12 + y // 12) % 2 else (150, 206, 200))
    d.rectangle((x0, 146, W, 149), fill=(170, 110, 70))
    for i, x in enumerate(range(x0, W, 14)): d.rectangle((x, G, x + 13, G + 6), fill=BIANCO if i % 2 else (190, 80, 80))
    d.rectangle((x0, G + 7, W, H), fill=(92, 70, 66))
def formaggio(d, x, y, s=1):
    d.polygon([(x, y), (x + 22 * s, y), (x + 22 * s, y - 13 * s)], fill=(255, 208, 90), outline=NERO); d.rectangle((x + 12 * s, y - 5 * s, x + 15 * s, y - 3 * s), fill=(220, 150, 50)); d.rectangle((x + 18 * s, y - 9 * s, x + 19 * s, y - 8 * s), fill=(220, 150, 50)); d.rectangle((x + 6 * s, y - 2 * s, x + 8 * s, y - 1), fill=(220, 150, 50))
CNB = CN(150)
def notte(im, d, t, x1):
    im.paste(CNB, (0, 90)); im.paste((12, 12, 34), (0, 0, W, 90)); r = random.Random(4)
    for _ in range(26):
        x, y, f = r.randrange(x1), r.randrange(94, 190), r.random() * 6
        if math.sin(t * 2 + f) > -.3: d.point((x, y), fill=BIANCO)
    im.paste((44, 66, 60), (0, G, x1, G + 5)); im.paste(FAN.crop((0, 0, x1, H - G - 5)), (0, G + 5))
    for x in range(2, x1, 5): d.line((x, G, x + (x * 3 % 3) - 1, G - 3 - x * 7 % 4), fill=(76, 120, 84))
def muro(im, d, x0, x1, y0=92):
    im.paste(MATT.crop((0, 0, x1 - x0, H - y0)), (x0, y0)); d.rectangle((x0, y0, x0 + 3, H), fill=(170, 166, 160)); d.rectangle((x1 - 3, y0, x1, H), fill=(246, 236, 214)); d.line((x0, y0, x0, H), fill=NERO)
# ------------------------------------------------------------------ 1: due occhi nel buco, poi la matita
def s1(im, d, t, T, F):
    tappezzeria(d, 0, 178); battiscopa(d, 170, 66); parquet(d, G); y = 205; m0 = F[1][0] - .15; u = ease((t - m0) / .55)
    a = np.asarray(im).astype(float); yy, xx = np.mgrid[0:H, 0:W]; k = np.clip(1.25 - np.hypot(xx - 84, yy - y) / 120, .3, 1.1); k = np.floor(k * 7) / 7; im.paste(Image.fromarray(np.minimum(255, a * k[..., None]).astype('u1'))); d = ImageDraw.Draw(im)
    foro(d, 84, y, 9)
    if t < m0 + .25: occhi(d, 84, y - 1, t + .1, 2, GIALLO, 9)
    if t < m0:
        p = (t * 1.6) % 1; rr = 14 + p * 26
        for i in range(16): q = i / 16 * 6.283; d.point((84 + math.cos(q) * rr, y + math.sin(q) * rr), fill=GIALLO)
    if t > m0:
        x = 190 - u * 100; matita(im, x, y, 120, 8); d = ImageDraw.Draw(im)
        if u >= 1: quota(d, 66, y - 9, y + 9, '6 mm', GIALLO, 'sx')
ev('s1', 0, 'boom'); ev('s1', fr('s1')[0][1][0] - .15, 'zip'); ev('s1', fr('s1')[0][1][0] + .4, 'toc')
# ------------------------------------------------------------------ 2: la porta di casa
def s2(im, d, t, T, F):
    notte(im, d, t, 92); cucina(im, d, 124); muro(im, d, 92, 124); fy = G - 13; d.rectangle((90, fy - 8, 126, fy + 8), fill=(14, 10, 18)); d.rectangle((126, 170, 128, 171), fill=NERO)
    formaggio(d, 146, 200, 1); d.rectangle((136, 200, 178, 204), fill=(150, 96, 60)); d.rectangle((140, 205, 143, G - 1), fill=(120, 74, 48)); d.rectangle((171, 205, 174, G - 1), fill=(120, 74, 48))
    x = 20 + 52 * ease((t - .1) / 1.5); topo(im, x, G, .62, t=t, cam=t < 1.6); d = ImageDraw.Draw(im); p = 1.5
    if t > p:
        on = int(t * 7) % 2 or t > p + .7; c = GIALLO if on else (120, 90, 40); d.rectangle((14, 128, 86, 146), fill=NERO, outline=c); d.rectangle((16, 130, 84, 144), outline=(190, 62, 78) if on else (80, 30, 40)); text(d, 'ENTRATA', 50, 134, c, 8, 'c')
        for i in range(3):
            if (int(t * 6) - i) % 4 != 3: freccia(d, 58 + i * 11, 160 + i * 17, 'giu', c, 4)
ev('s2', .1, 'passo'); [ev('s2', .1 + i * .13, 'passo', i) for i in range(1, 12)]; ev('s2', 1.5, 'click'); ev('s2', 1.7, 'click'); ev('s2', 2.2, 'premio')
# ------------------------------------------------------------------ 3: gomma? no, ossa
def s3(im, d, t, T, F):
    b = F[1][0]; c = b + .95
    if t < c:
        im.paste((236, 132, 150), (0, 0, W, H))
        for y in range(-20, H, 24):
            for x in range(0, W + 24, 24): d.rectangle((x + (y // 24 % 2) * 12, y + int(t * 20) % 24, x + 5 + (y // 24 % 2) * 12, y + 5 + int(t * 20) % 24), fill=(246, 158, 172))
        w = abs(math.sin(t * 5.5)); L = int(100 + 56 * w); h = int(58 - 26 * w); v = Image.new('RGBA', (130, 60)); topo(v, 122, 58, 1.0, t=0, col=((250, 120, 160), (255, 180, 200), (214, 80, 124)), coda=.3); v = v.resize((L, h + 14), 0); paste(im, v, 90 - L // 2, G - h - 14); d = ImageDraw.Draw(im); d.rectangle((0, G, W, G + 2), fill=(190, 80, 104))
        if t > b + .2: q = min(1, (t - b - .2) / .12); r = 46 * q; [d.line((90 - r + i, 196 - r, 90 + r + i, 196 + r), fill=ROSSO, width=5) or d.line((90 + r + i, 196 - r, 90 - r + i, 196 + r), fill=ROSSO, width=5) for i in (0, 1)]; cartello(d, 90, 256, 'NON È GOMMA', BIANCO, NERO)
    else:
        im.paste((10, 14, 44), (0, 0, W, H)); u = t - c
        for y in range(0, H, 16): d.line((0, y, W, y), fill=(18, 26, 70))
        for x in range(0, W, 16): d.line((x, 0, x, H), fill=(18, 26, 70))
        topo(im, 156, 226, 1.42, t=t * .5, raggi=True, coda=.55); d = ImageDraw.Draw(im); sy = 130 + (u * 70) % 110; d.line((0, sy, W, sy), fill=CIANO); d.line((0, sy + 1, W, sy + 1), fill=AZZ); d.rectangle((6, 112, 173, 248), outline=AZZ)
        text(d, 'RAGGI X', 12, 118, CIANO); cartello(d, 90, 256, 'OSSA: CI SONO', (200, 255, 220), NERO)
ev('s3', .1, 'gorgo2'); ev('s3', fr('s3')[0][1][0] + .2, 'errore'); ev('s3', fr('s3')[0][1][0] + .95, 'boom'); [ev('s3', fr('s3')[0][1][0] + 1.0 + i * .18, 'sale', i * 2) for i in range(7)]
# ------------------------------------------------------------------ 4: i baffi misurano
def s4(im, d, t, T, F):
    im.paste((52, 44, 70), (0, 0, W, H)); m = MATT.resize((120, 660), 0); im.paste(m.crop((0, 60, 58, 60 + H)), (122, 0)); d.rectangle((118, 0, 124, H), fill=(170, 166, 160)); d.line((118, 0, 118, H), fill=NERO); fy, r = 186, 34; d.rectangle((118, fy - r, W, fy + r), fill=(14, 10, 18)); d.line((118, fy - r, W, fy - r), fill=NERO)
    im.paste((44, 66, 60), (0, 262, 118, H)); b = F[1][0]; ok = t > F[1][1] - .7; x = 104 + 8 * ease((t - .2) / .8) + math.sin(t * 7) * 1.2
    # muso grande
    d.ellipse((x - 112, fy - 40, x - 14, fy + 46), fill=PEL, outline=NERO); d.polygon([(x - 50, fy - 30), (x, fy - 3), (x, fy + 7), (x - 50, fy + 36)], fill=PEL); d.line((x - 48, fy - 31, x, fy - 3), fill=NERO); d.line((x - 48, fy + 37, x, fy + 7), fill=NERO); d.ellipse((x - 104, fy - 36, x - 34, fy + 14), fill=PEL_L); d.ellipse((x - 106, fy - 26, x - 30, fy + 30), fill=PEL); d.ellipse((x - 100, fy + 20, x - 40, fy + 44), fill=PEL_D); d.ellipse((x - 104, fy + 10, x - 34, fy + 38), fill=PEL)
    d.ellipse((x - 112, fy - 78, x - 66, fy - 26), fill=PEL_D, outline=NERO); d.ellipse((x - 104, fy - 70, x - 74, fy - 36), fill=ROSA); d.ellipse((x - 46, fy - 16, x - 34, fy - 4), fill=NERO); d.rectangle((x - 39, fy - 14, x - 37, fy - 12), fill=BIANCO); d.ellipse((x - 4, fy - 4, x + 5, fy + 6), fill=(210, 90, 110), outline=NERO); d.line((x - 26, fy + 18, x - 8, fy + 13), fill=NERO)
    P_ = []
    for i, a in enumerate((-1, -.55, .55, 1)):
        w = math.sin(t * 22 + i * 1.3) * 3; tx, ty = 126 + i % 2 * 8 + (4 if abs(a) < 1 else 0), fy + a * (r - 1) + (w if t < b else w * .25); mx_, my_ = (x + tx) / 2 - 4, fy + a * r * .75; d.line((x - 14, fy + 4 + a * 5, mx_, my_), fill=BIANCO); d.line((mx_, my_, tx, ty), fill=BIANCO); P_.append((tx, ty, abs(a)))
    if t > b:
        for tx, ty, a in P_:
            if a == 1 and int(t * 9) % 2: scintille(d, tx, ty, .03, 6, GIALLO); d.rectangle((tx - 1, ty - 1, tx + 1, ty + 1), fill=GIALLO)
        n = min(10, int((t - b) / max(.1, F[1][1] - .7 - b) * 10)); d.rectangle((14, 270, 112, 288), fill=NERO, outline=BIANCO)
        for i in range(n): d.rectangle((19 + i * 9, 275, 25 + i * 9, 283), fill=VERDE if ok else GIALLO)
    if ok: cartello(d, 64, 250, 'CI PASSO!', VERDE, NERO)
[ev('s4', .3 + i * .16, 'blip2', i) for i in range(7)]; [ev('s4', fr('s4')[0][1][0] + i * .22, 'sale', i) for i in range(9)]; ev('s4', fr('s4')[0][1][1] - .7, 'premio')
# ------------------------------------------------------------------ 5: il cranio decide
def pezzo(im, d, y0, r, nx, t, esito, scr):
    fy = y0 + 46; im.paste((52, 44, 70), (0, y0, W, y0 + 84)); im.paste((44, 66, 60), (0, y0 + 74, W, y0 + 84)); v = Image.new('RGB', (W, H)); im.paste(MATT.resize((90, 495), 0).crop((0, 20, 78, 104)), (112, y0)); d.rectangle((108, y0, 112, y0 + 83), fill=(170, 166, 160)); d.line((108, y0, 108, y0 + 83), fill=NERO); d.rectangle((108, fy - r, W, fy + r), fill=(14, 10, 18))
    topo(im, nx, y0 + 74, 1.62, foro=(109, 200, fy, r + 1) if esito else None, t=t, orecchie=.9); d = ImageDraw.Draw(im)
    k = int(math.sin(t * 9) > -.3); hx = nx - 19
    if k: d.ellipse((hx - 17, fy - 12, hx + 11, fy + 11), outline=BIANCO); d.ellipse((hx - 16, fy - 11, hx + 10, fy + 10), outline=BIANCO); d.line((hx + 10, fy + 3, nx - 2, fy + 2), fill=BIANCO)
    cartello(d, 146, y0 + 5, scr, GIALLO, NERO)
    if esito == 0 and nx > 105: cartello(d, 40, y0 + 5, 'NO', BIANCO, ROSSO)
    if esito and nx > 128: cartello(d, 40, y0 + 5, 'SÌ', BIANCO, VERD2)
def s5(im, d, t, T, F):
    im.paste(NERO, (0, 0, W, H)); b = F[1][0]; u = t - .25; col = [.55, 1.15]; x = 74 + 34 * ease(u / .35)
    for q in col[1:]:
        if u > q - .3: x = 108 - 12 * math.sin(min(1, (u - q + .3) / .3) * math.pi)
    pezzo(im, d, 98, 9, x - (1 if any(0 < u - q < .1 for q in (.35, 1.15)) else 0), t, 0, '4 mm'); d = ImageDraw.Draw(im)
    for q in (.35, 1.15): scintille(d, 109, 144, u - q, 8, GIALLO)
    x2 = 70 + 34 * ease((t - b) / .5) + 46 * ease((t - b - .9) / 1.6); pezzo(im, d, 186, 14, x2, t, 1, '6 mm')
ev('s5', .6, 'toc'); ev('s5', 1.4, 'toc', 4); ev('s5', 1.5, 'errore'); ev('s5', fr('s5')[0][1][0] + .9, 'zip'); ev('s5', fr('s5')[0][1][0] + 2.0, 'premio')
# ------------------------------------------------------------------ 6 e 7: si strizza, e pop
FY = G - 15
def dentro(im, d, t, nx, raggi, scossa=0):
    notte(im, d, t, 58); cucina(im, d, 116); muro(im, d, 58, 116); d.rectangle((56, FY - 9, 118, FY + 9), fill=(14, 10, 18)); d.line((58, FY - 9, 116, FY - 9), fill=(90, 50, 44)); d.line((58, FY + 9, 116, FY + 9), fill=(90, 50, 44))
    topo(im, nx + scossa, G, 1.16, foro=(58, 116, FY, 9), t=t, cam=True, raggi=raggi)
def s6(im, d, t, T, F):
    a, b = F[1]; f = b - .35
    if t < a: nx = 52 + 34 * ease((t - .1) / 1.8)
    elif t < f: nx = 86 + 66 * ease((t - a) / (f - a))
    else: nx = 152 + math.sin(t * 40) * 1.2
    rx = a + .1 < t < a + 2.2; dentro(im, d, t, nx, rx); d = ImageDraw.Draw(im)
    if rx: cartello(d, 90, 106, 'COSTOLE PIEGATE', CIANO, NERO)
    if t >= f:
        for i in range(5): u = (t * 2 + i * .2) % 1; x = 20 + i * 7; d.line((x, G - 34 - u * 10, x + 1, G - 31 - u * 10), fill=CIANO)
        if int(t * 8) % 2: cartello(d, 60, 106, 'NNNGH...', GIALLO, NERO)
[ev('s6', .2 + i * .24, 'passo', i) for i in range(8)]; ev('s6', _s6[1][0], 'gorgo2'); ev('s6', _s6[1][0] + 1.4, 'gorgo2'); [ev('s6', _s6[1][1] - .3 + i * .16, 'blip2', i) for i in range(6)]
def s7(im, d, t, T, F):
    u = ease(t / .28); im.paste((206, 160, 108), (0, 0, W, 92)); cucina(im, d, 0); d.rectangle((0, 92, 20, G), fill=(246, 236, 214)); d.rectangle((0, FY - 9, 21, FY + 9), fill=(14, 10, 18)); d.rectangle((108, 196, 176, 201), fill=(150, 96, 60)); d.rectangle((114, 202, 118, G - 1), fill=(120, 74, 48)); d.rectangle((166, 202, 170, G - 1), fill=(120, 74, 48))
    s = 1.24; salto = 30 * math.sin(min(1, t / .5) * math.pi); topo(im, 60 + 84 * u, G - salto, s, t=t, cam=False); d = ImageDraw.Draw(im); formaggio(d, 128 + (6 if t > .5 else 0), G - 2 if t > .5 else 196, 1.3)
    if t < .75:
        c = 34; pts = []
        for i in range(18): r = c * (1 if i % 2 else .62) * min(1, t / .1); q = i / 18 * 6.283; pts.append((52 + math.cos(q) * r * 1.35, 148 + math.sin(q) * r * .8))
        d.polygon(pts, fill=GIALLO, outline=NERO); text(d, 'POP!', 54, 141, ROSSO, 16, 'c', BIANCO)
ev('s7', 0, 'pop'); ev('s7', .02, 'boom'); ev('s7', .5, 'morso'); ev('s7', .8, 'morso'); ev('s7', 1.1, 'morso')
# ------------------------------------------------------------------ 8: dieci cucciolate
_mini = Image.new('RGBA', (46, 22)); topo(_mini, 40, 20, .34, coda=.8); MINI = _mini.crop((0, 2, 46, 21)); MESI = 'GEN FEB MAR APR MAG GIU LUG AGO SET OTT NOV DIC'.split()
def s8(im, d, t, T, F):
    im.paste((62, 46, 74), (0, 0, W, H)); tappezzeria(d, 0, H, (62, 46, 74), (74, 56, 88)); b = F[1][0]; z = F[1][1] - .25; n = 0 if t < b else min(10, 1 + int((t - b) / (z - b) * 10))
    if t < b:
        topo(im, 128, 226, 1.3, t=t); d = ImageDraw.Draw(im); d.rectangle((30, 227, 150, 231), fill=(150, 96, 60)); d.polygon([(99, 186), (88, 179), (88, 193)], fill=ROSSO); d.polygon([(99, 186), (110, 179), (110, 193)], fill=ROSSO); d.rectangle((97, 184, 101, 188), fill=(255, 150, 160))
        for i in range(4):
            u = (t * .8 + i * .25) % 1; x, y = 128 + i * 9 - 10, 170 - u * 50; d.rectangle((x, y, x + 2, y + 2), fill=ROSA); d.rectangle((x + 4, y, x + 6, y + 2), fill=ROSA); d.rectangle((x, y + 2, x + 6, y + 4), fill=ROSA); d.rectangle((x + 2, y + 5, x + 4, y + 6), fill=ROSA)
    else:
        for r_ in range(n):
            for c in range(5):
                x, y = 1 + c * 35 - (r_ % 2) * 8, 126 + r_ * 14 + round(abs(math.sin(t * 9 + c + r_ * 2)) * -3); paste(im, MINI, x - 6, y)
        m = MESI[min(11, int((t - b) / (z - b) * 12))]; d.rectangle((10, 98, 62, 120), fill=BIANCO, outline=NERO); d.rectangle((10, 98, 62, 103), fill=ROSSO); text(d, m, 36, 108, NERO, 8, 'c'); cartello(d, 122, 107, f'{n} CUCCIOLATE' if n > 1 else '1 CUCCIOLATA', GIALLO, NERO) if n < 10 else cartello(d, 120, 107, '10 CUCCIOLATE', GIALLO, NERO)
ev('s8', .1, 'premio'); _b8 = fr('s8')[0][1]; [ev('s8', _b8[0] + i * (_b8[1] - .25 - _b8[0]) / 10, 'pianta', i) for i in range(10)]
# ------------------------------------------------------------------ 9: la schiuma
def parete(im, d, y=205): tappezzeria(d, 0, 178, (120, 110, 146), (136, 126, 164)); battiscopa(d, 170, 66); parquet(d, G)
SCH = [(random.Random(i).gauss(0, 9), random.Random(i + 50).gauss(0, 8), 5 + i % 4) for i in range(26)]
def s9(im, d, t, T, F):
    parete(im, d); y, x = 200, 90; foro(d, x, y, 17); b = F[1][0]; k = ease((t - .2) / 1.0); mor = 0 if t < b - .25 else min(8, int((t - b + .25) / .17) + 1); r_ = random.Random(3)
    if mor > 2: occhi(d, x, y - 1, t, 3, GIALLO, 13)
    v = Image.new('RGBA', (W, H)); q = ImageDraw.Draw(v)
    for i, (a, c, r) in enumerate(SCH[:int(26 * k)]): q.ellipse((x + a - r - 1, y + c - r - 1, x + a + r + 1, y + c + r + 1), fill=(176, 140, 60))
    for i, (a, c, r) in enumerate(SCH[:int(26 * k)]): q.ellipse((x + a - r, y + c - r, x + a + r, y + c + r), fill=(246, 214, 120) if i % 3 else (255, 234, 160)); q.point((x + a - 1, y + c - 1), fill=(214, 172, 84))
    for i in range(mor): a = i * 2.4; rr = 3 + i * 1.6; cx, cy = x + math.cos(a) * rr, y + math.sin(a) * rr; q.ellipse((cx - 8, cy - 7, cx + 8, cy + 7), fill=(0, 0, 0, 0))
    paste(im, v, 0, 0); d = ImageDraw.Draw(im)
    if t < 1.35: x0 = 122; d.rectangle((x0, 214, x0 + 16, 262), fill=(240, 150, 60), outline=NERO); d.rectangle((x0 + 2, 226, x0 + 14, 240), fill=BIANCO); d.rectangle((x0 + 5, 207, x0 + 11, 214), fill=GRIG2, outline=NERO); d.line((x0 + 5, 210, x + 12, y + 4), fill=BIANCO, width=2)
    if mor:
        for i in range(12): u = ((t - b) * 1.7 + i * .083) % 1; d.rectangle((x - 20 + i * 3.6, y + 14 + u * 34, x - 18 + i * 3.6, y + 16 + u * 34), fill=(255, 234, 160))
        cartello(d, 90, 120 + int(t * 10) % 2, 'GNAM GNAM', GIALLO, NERO)
ev('s9', .2, 'vento'); [ev('s9', fr('s9')[0][1][0] - .25 + i * .17, 'morso', i) for i in range(8)]
# ------------------------------------------------------------------ 10: lana d'acciaio
def s10(im, d, t, T, F):
    parete(im, d); y, x = 200, 90; foro(d, x, y, 17); a, b = F[1]; k = min(1, max(0, (t - .3) / .9)); r_ = random.Random(6)
    if t < .5: occhi(d, x, y - 1, t, 3, GIALLO, 13)
    for i in range(int(110 * k)):
        p, q, rr = r_.random() * 6.28, r_.random() * 6.28, 15 * math.sqrt(r_.random()); cx, cy = x + math.cos(p) * rr * .8, y + math.sin(p) * rr * .8; w = 5; d.arc((cx - w, cy - w * .7, cx + w, cy + w * .7), int(q * 57), int(q * 57) + 190, fill=r_.choice(((210, 222, 232), (150, 168, 184), (104, 120, 140))))
    sg = ease((t - (a + 1.4)) / .9)
    if sg > 0:
        for i in range(int(60 * sg)): q = i / 60 * 6.283 - 1.57; cx, cy = x + math.cos(q) * 18, y + math.sin(q) * 18; d.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=BIANCO); d.point((cx + 1, cy + 2), fill=GRIGIO)
        if sg < 1: q = sg * 6.283 - 1.57; cx, cy = x + math.cos(q) * 18, y + math.sin(q) * 18; d.polygon([(cx, cy), (cx + 12, cy + 22), (cx + 20, cy + 17)], fill=(240, 150, 60), outline=NERO); d.rectangle((cx + 13, cy + 20, cx + 30, cy + 54), fill=(90, 130, 200), outline=NERO)
    for q in (F[0][1] + .2, F[0][1] + .75):
        u = t - q; scintille(d, x, y, u, 10, BIANCO, 120)
        if 0 < u < .4: cartello(d, 90, 122, 'CLANG!', BIANCO, ROSSO)
    if t > b - .35: s = 0 if t > b - .2 else 3; cartello(d, 90, 122 + s, 'BUCO CHIUSO', VERDE, NERO, 8, VERDE)
    if a + .1 < t < a + 1.4: cartello(d, 90, 122, "LANA D'ACCIAIO", CIANO, NERO)
    elif a + 1.4 <= t <= b - .35: cartello(d, 90, 122, 'SIGILLANTE', BIANCO, NERO)
_f10 = fr('s10')[0]; ev('s10', .3, 'sega'); ev('s10', .7, 'sega'); [(ev('s10', q, 'toc', 9), ev('s10', q, 'click')) for q in (_f10[0][1] + .2, _f10[0][1] + .75)]; [ev('s10', _f10[1][0] + 1.4 + i * .15, 'blip2', i) for i in range(6)]; ev('s10', _f10[1][1] - .35, 'premio')
# ------------------------------------------------------------------ 11: il giro con la matita
def casa(im, d, ox, t, luci=True):
    """casa vista in sezione, larga: scorre sotto la matita. tre buchi: porta, tubo del lavello, presa d'aria"""
    X = lambda v: int(v - ox); d.rectangle((0, 0, W, 92), fill=(196, 170, 132)); d.rectangle((0, 92, W, G), fill=(232, 210, 170)); d.rectangle((0, 90, W, 93), fill=(250, 240, 214)); d.rectangle((0, 206, W, G), fill=(206, 180, 146)); d.line((0, 206, W, 206), fill=(170, 140, 108)); parquet(d, G)
    d.rectangle((X(20), 126, X(66), G), fill=(140, 86, 56), outline=NERO); d.rectangle((X(26), 134, X(60), 172), outline=(104, 60, 40)); d.rectangle((X(26), 180, X(60), 222), outline=(104, 60, 40)); d.rectangle((X(56), 178, X(60), 182), fill=GIALLO)
    d.rectangle((X(116), 160, X(196), 170), fill=GRIGIO, outline=NERO); d.rectangle((X(120), 170, X(192), G), fill=(120, 164, 170), outline=NERO); d.rectangle((X(126), 178, X(186), G - 4), fill=(48, 40, 58)); d.line((X(150), 144, X(150), 160), fill=GRIG2, width=3); d.line((X(150), 144, X(162), 144), fill=GRIG2, width=3); d.rectangle((X(153), 170, X(158), 204), fill=GRIGIO, outline=NERO); d.rectangle((X(153), 200, X(176), 205), fill=GRIGIO, outline=NERO)
    d.rectangle((X(232), 176, X(262), 204), fill=BIANCO, outline=NERO)
    for y in range(180, 202, 5): d.line((X(236), y, X(258), y), fill=GRIG2, width=2)
    d.rectangle((X(286), 120, X(330), 160), fill=(60, 80, 140), outline=BIANCO); d.line((X(308), 120, X(308), 160), fill=BIANCO); d.line((X(286), 140, X(330), 140), fill=BIANCO)
BUCHI = [(72, 224), (170, 216), (247, 190)]
def s11(im, d, t, T, F):
    a1, a2 = F[1][0], F[2][0]
    if t < a1 - .1:
        im.paste(CT(H), (0, 0)); d.rectangle((0, G, W, H), fill=(64, 92, 72)); q = palazzo(86, 2, 34, 3, 3, gr=True, acc=.6, seed=5); paste(im, q, 46, G - q.height + 1); d = ImageDraw.Draw(im); x = 34 + 100 * ease(t / 1.4); y = 186 + 16 * math.sin(t * 3); d.line((x + 13, y + 13, x + 28, y + 28), fill=(150, 90, 50), width=5); d.ellipse((x - 18, y - 18, x + 18, y + 18), outline=NERO, width=4); d.ellipse((x - 17, y - 17, x + 17, y + 17), outline=GRIGIO, width=2); text(d, '?', x + 1, y - 7, GIALLO, 16, 'c', NERO); return
    g = t - a1; dur = a2 - a1 + .7; pos = [(BUCHI[i], a1 + .35 + i * (dur - .5) / 2.6) for i in range(3)]; ox = 0; mx_, my_ = BUCHI[0][0] + 40, 200
    tt = [p[1] for p in pos]; cx = np.interp(t, [a1, tt[0], tt[0] + .35, tt[1], tt[1] + .35, tt[2], tt[2] + 5], [30, 72, 72, 170, 170, 247, 247]); ox = min(170, max(0, cx - 84)); casa(im, d, ox, t); d = ImageDraw.Draw(im)
    for (bx, by), q in pos: foro(d, bx - ox, by, 5)
    vic = min(range(3), key=lambda i: abs(t - tt[i] - .15)); by = np.interp(t, [tt[0], tt[0] + .35, tt[1], tt[1] + .35, tt[2]], [224, 224, 216, 216, 190]); dentro_ = max([ease((t - q) / .15) * (1 - ease((t - q - .3) / .15)) for q in tt[:2]] + [ease((t - tt[2]) / .15) * (1 - ease((t - a2 - .9) / .3))]); matita(im, cx - ox + 4 + 12 * (1 - dentro_), by, 84, 5); d = ImageDraw.Draw(im); n = sum(t > q + .1 for q in tt); cartello(d, 90, 108, f'BUCHI: {n}', GIALLO, NERO)
    for (bx, by_), q in pos:
        if t > q + .15: d.rectangle((bx - ox - 8, by_ - 8, bx - ox + 8, by_ + 8), outline=ROSSO if int(t * 6) % 2 else GIALLO)
    if t > a2 + 1.0:
        for (bx, by_), _ in pos: occhi(d, bx - ox, by_ - 1, t, 1, GIALLO, 5)
ev('s11', .2, 'zip'); _f11 = fr('s11')[0]; _d = _f11[2][0] - _f11[1][0] + .7; [(ev('s11', _f11[1][0] + .35 + i * (_d - .5) / 2.6, 'toc', i), ev('s11', _f11[1][0] + .5 + i * (_d - .5) / 2.6, 'moneta', i * 2)) for i in range(3)]; ev('s11', _f11[2][0] + 1.0, 'boom')
# ------------------------------------------------------------------ 12: la casa piena di occhi (si riaggancia all'inizio)
OCC = [(24, 214), (60, 224), (104, 212), (150, 222), (132, 196), (40, 190), (88, 190), (164, 194), (72, 206), (118, 226)]
def s12(im, d, t, T, F):
    tappezzeria(d, 0, 178, (44, 54, 60), (52, 64, 70)); battiscopa(d, 170, 66); parquet(d, G); im.paste(scuro(im, .45)); d = ImageDraw.Draw(im); n = min(len(OCC), 1 + int(t / .16))
    for i, (x, y) in enumerate(OCC[:n]): foro(d, x, y, 7); occhi(d, x, y - 1, t + i * .37, 1, GIALLO, 6)
    if t > F[1][0] - .1:
        s = 0 if t > F[1][0] else 4; d.rectangle((22, 112 + s, 158, 154 + s), fill=NERO, outline=GIALLO); d.rectangle((24, 114 + s, 156, 152 + s), outline=GIALLO); text(d, 'BUCHI IN CASA', 90, 121 + s, BIANCO, 8, 'c'); text(d, '?' if int(t * 3) % 2 else '_', 90, 134 + s, GIALLO, 16, 'c')
[ev('s12', i * .16, 'blip2', i) for i in range(10)]; ev('s12', fr('s12')[0][1][0] - .1, 'premio')
