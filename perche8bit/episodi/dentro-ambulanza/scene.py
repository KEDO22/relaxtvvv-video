"""Un'ambulanza di base tagliata a meta', pezzo per pezzo, con le quantita' della scheda AREU MOD 74 A."""
from base import *
import mondo
MUSICA = [('officina', 's1', 's4'), ('catalogo', 's4', 's6'), ('officina', 's6', 's8'), ('buffo', 's8', 's10'), ('segreto', 's10', 's11'), ('squadra', 's11', None)]
BRANI_MIEI = {
 'officina': dict(accordi='D G D A Bb C D D', voci=[('D5:1 F#5:1 A5:1 D5:2 A4:1|B4:1 D5:1 G5:1 D5:3|F#5:1 A5:1 F#5:1 D5:2 F#5:1|E5:2 C#5:1 A4:3|D5:1 F5:1 Bb5:1 F5:3|E5:1 G5:1 C6:1 G5:3|A5:1 F#5:1 D5:1 F#5:1 A5:2|D6:4 -:2', .075, .25, 'p')], bat=.032, modo='x'),
 'catalogo': dict(accordi='G Em C D G Em Am D', voci=[('G5:1 -:1 B5:1 G5:1 D5:2|E5:1 -:1 G5:1 E5:1 B4:2|C5:1 -:1 E5:1 G5:1 C6:2|A5:2 F#5:1 D5:3|B5:1 -:1 D6:1 B5:1 G5:2|G5:1 -:1 B5:1 G5:1 E5:2|E5:1 A5:1 C6:1 E5:3|F#5:1 A5:1 D6:1 A5:3', .07, .125, 'p')], bat=.026, modo='barca'),
 'buffo': dict(accordi='C C F F G G C C', voci=[('C5:1 -:1 C5:1 E5:1 -:1 G5:1|C5:1 -:1 G4:1 E4:3|F5:1 -:1 F5:1 A5:1 -:1 C6:1|F5:1 -:1 C5:1 A4:3|G5:1 F#5:1 G5:1 B5:1 -:1 D6:1|G5:1 -:1 D5:1 B4:3|E5:1 Eb5:1 E5:1 C6:3|C5:2 -:4', .08, .125, 'p')], bat=.022, modo='barca'),
 'segreto': dict(accordi='Dm Bb Gm A', voci=[('D5:2 C#5:1 D5:3|F5:2 E5:1 D5:3|Bb4:2 A4:1 G4:3|A4:1 C#5:1 E5:1 C#5:3', .08, .5, 'p')], bat=.012, modo='lento'),
 'squadra': dict(accordi='C G Am F C G F C', voci=[('G4:1 C5:1 E5:1 G5:3|B4:1 D5:1 G5:1 B5:3|C5:1 E5:1 A5:1 C6:2 B5:1|A5:2 G5:1 F5:3|G5:1 E5:1 G5:1 C6:3|D6:2 B5:1 G5:3|A5:1 C6:1 A5:1 F5:2 A5:1|C6:5 -:1', .085, .25, 'p')], bat=.032, modo='x')}
EFFETTI_MIEI = {
 'lama': lambda P, Z, t, p: (Z(t, 5200, .5, .09, .6), P(t, 720, .5, .04, .25, f2=1100)),
 'spunta': lambda P, Z, t, p: P(t, 900 + p % 6 * 70, .03, .045, .25),
 'soffio': lambda P, Z, t, p: Z(t, 9000, .7, .05, .35),
 'aspira': lambda P, Z, t, p: (Z(t, 2200, .8, .07, .9), P(t, 190, .8, .05, .25, f2=330)),
 'pugno': lambda P, Z, t, p: (P(t, 190, .25, .5, forma='t', f2=40, dec=.1), Z(t, 3000, .2, .18, .05)),
 'gelo': lambda P, Z, t, p: [P(t + i * .05, 1600 + i * 190, .07, .035, .25) for i in range(7)],
 'squawk': lambda P, Z, t, p: (P(t, 700, .1, .09, .25, f2=1500), P(t + .14, 1300, .16, .09, .25, f2=520)),
 'bip': lambda P, Z, t, p: P(t, 2100, .09, .06, .5)}
ROS, TEAL, TEAL2, ARA = (206, 58, 74), (64, 156, 160), (110, 200, 196), (244, 132, 44)
def sfondo(im, d, c, c2, t, k=0):
    d.rectangle((0, 0, W, H), fill=c)
    if k == 0:
        for y in range(-20, H, 20):
            for x in range(-20, W + 20, 20): xx, yy = x + int(t * 8) % 20, y + int(t * 8) % 20; d.rectangle((xx + 8, yy + 4, xx + 11, yy + 15), fill=c2); d.rectangle((xx + 4, yy + 8, xx + 15, yy + 11), fill=c2)
    elif k == 1: [d.line((x + int(t * 14) % 24, 0, x - 120 + int(t * 14) % 24, H), fill=c2, width=6) for x in range(0, W + 150, 24)]
    else: [d.rectangle((0, y, W, y + 5), fill=c2) for y in range(0, H, 12)]
_g = ["..hhh..", ".hhhhh.", "..ppk..", "..ppp..", ".ccccc.", "cyyyyyc", "p.ccc.p", "..jjj..", "..j.j..", "..y.y..", "..n.n.."]
_gs = _g[:2] + ["p.ppk.p", "c.ppp.c", "ccccccc", ".yyyyy.", "..ccc.."] + _g[7:]; _gp = _g[:8] + [".j...j.", ".y...y.", "n....n."]
def socc(im, x, y, posa=0, k=3, flip=False, h=(70, 46, 40), p=(240, 190, 150)):
    q = spr({0: _g, 1: _gp, 2: _gs}[posa], dict(P, c=ARA, j=ARA, y=(250, 240, 150), h=h, n=(40, 36, 50), p=p), flip); q = q.resize((q.width * k, q.height * k), 0); paste(im, q, x - q.width // 2, y - q.height)
# ------------------------------------------------------------------ l'ambulanza grande, chiusa o tagliata
def bombola(d, x, y, w, h, c=(236, 240, 244)):
    d.rounded_rectangle((x, y, x + w, y + h), w // 2, fill=c, outline=NERO); d.rectangle((x + 1, y + h // 2, x + w - 1, y + h - 1), fill=c); d.rectangle((x, y + h - 3, x + w, y + h), fill=NERO); d.line((x + 2, y + w // 2, x + 2, y + h - 5), fill=BIANCO); d.rectangle((x + w // 2 - 1, y - 4, x + w // 2 + 2, y), fill=GRIG2); d.rectangle((x + w // 2 - 3, y - 6, x + w // 2 + 4, y - 4), fill=GIALLO)
def grande_amb(t, aperta=0.0, bianco=1.0, luci=True, base=(96, 104, 122)):
    im = Image.new('RGBA', (176, 104)); d = ImageDraw.Draw(im); S = [(3, 14), (120, 14), (134, 26), (150, 50), (172, 58), (172, 88), (3, 88)]; d.polygon(S, fill=base)
    if bianco > 0:
        m = Image.new('L', im.size); ImageDraw.Draw(m).polygon(S, fill=255); m.paste(0, (3 + int(170 * bianco), 0, 176, 104)); im.paste(BIANCO, (0, 0), m)
    d.polygon(S, outline=NERO); d.rectangle((4, 82, 171, 87), fill=(190, 196, 208)); d.rectangle((4, 52, 171, 62), fill=ARA if bianco >= 1 else (120, 110, 116))
    if bianco >= 1: [d.polygon([(x, 62), (x + 9, 52), (x + 15, 52), (x + 6, 62)], fill=(255, 210, 110)) for x in range(5, 158, 17)]
    d.polygon([(122, 22), (132, 29), (146, 50), (122, 50)], fill=(120, 196, 230), outline=NERO); d.line((127, 28, 139, 47), fill=BIANCO, width=2); d.line((118, 15, 118, 86), fill=GRIGIO); d.rectangle((168, 64, 172, 71), fill=GIALLO); d.rectangle((3, 64, 6, 73), fill=ROS); d.rectangle((110, 66, 116, 68), fill=NERO)
    if aperta < 1:
        d.rectangle((76, 24, 108, 42), fill=(120, 196, 230), outline=NERO); d.line((82, 40, 94, 26), fill=BIANCO, width=2); d.rectangle((34, 21, 44, 47), fill=ROS); d.rectangle((26, 29, 52, 39), fill=ROS); d.line((68, 15, 68, 86), fill=GRIGIO)
    if aperta > 0:
        x1 = 6 + int(110 * aperta); q = Image.new('RGBA', (111, 66)); e = ImageDraw.Draw(q); e.rectangle((0, 0, 110, 65), fill=(226, 238, 240)); e.rectangle((0, 56, 110, 65), fill=(110, 122, 140)); e.rectangle((0, 0, 110, 3), fill=(255, 252, 214))
        e.rectangle((36, 5, 108, 20), fill=(196, 214, 222), outline=GRIG2); [e.line((36 + i * 18, 5, 36 + i * 18, 20), fill=GRIG2) for i in range(1, 4)]; [e.rectangle((42 + i * 18, 12, 47 + i * 18, 14), fill=GRIG2) for i in range(4)]
        bombola(e, 3, 18, 8, 37); bombola(e, 14, 18, 8, 37); e.rectangle((26, 24, 34, 32), fill=TEAL, outline=NERO); e.ellipse((28, 26, 32, 30), fill=BIANCO)
        e.rectangle((92, 24, 108, 38), fill=(240, 190, 60), outline=NERO); e.polygon([(101, 26), (96, 32), (100, 32), (98, 37), (104, 30), (100, 30)], fill=NERO)
        e.rounded_rectangle((30, 40, 88, 46), 2, fill=TEAL, outline=NERO); e.polygon([(30, 41), (36, 41), (46, 30), (41, 28)], fill=TEAL2, outline=NERO); e.line((40, 46, 52, 56), fill=GRIG2, width=2); e.line((78, 46, 66, 56), fill=GRIG2, width=2); [e.ellipse((x, 53, x + 5, 58), fill=NERO) for x in (38, 76)]; e.rectangle((96, 44, 108, 56), fill=ROS, outline=NERO); e.rectangle((98, 36, 101, 44), fill=(130, 50, 60))
        q = q.crop((0, 0, max(1, int(110 * aperta)), 66)); im.paste(q, (6, 17), q); d.line((x1, 15, x1, 86), fill=ROS, width=2) if aperta < 1 else d.rectangle((5, 16, 117, 83), outline=ROS)
    for x in (30, 142): d.ellipse((x - 14, 74, x + 14, 102), fill=NERO); d.ellipse((x - 7, 81, x + 7, 95), fill=GRIGIO); d.ellipse((x - 2, 86, x + 2, 90), fill=NERO)
    on = int(t * 7) % 2
    for k, x in enumerate((14, 102)): d.rectangle((x, 7, x + 14, 14), fill=(90, 190, 255) if luci and on == k else (40, 70, 150), outline=NERO)
    return im
def garage(im, d, t):
    d.rectangle((0, 0, W, H), fill=(54, 62, 92)); [d.line((0, y, W, y), fill=(64, 74, 106)) for y in range(4, 236, 14)]; [d.line((x + (y // 14 % 2) * 14, y + 4, x + (y // 14 % 2) * 14, y + 18), fill=(64, 74, 106)) for y in range(0, 232, 14) for x in range(0, W, 28)]
    for x in (34, 118): d.polygon([(x + 6, 94), (x + 24, 94), (x + 58, 240), (x - 28, 240)], fill=(74, 84, 116)); d.rectangle((x, 90, x + 30, 95), fill=(255, 250, 200), outline=NERO)
    d.rectangle((0, 240, W, H), fill=(104, 108, 124)); d.line((0, 240, W, 240), fill=(170, 174, 190)); [d.rectangle((i * 24 - 4, 262, i * 24 + 8, 267), fill=GIALLO) for i in range(9)]
# ------------------------------------------------------------------ 1
def s1(im, d, t, T, F):
    garage(im, d, t); c = ease((t - .25) / (F[1][0] - .3)); paste(im, grande_amb(t, c), 2, 142); d = ImageDraw.Draw(im); x = 8 + 110 * c
    if c < 1:
        d.line((x, 104, x, 128), fill=GRIG2, width=3); R = 24; cy = 150; P_ = [(x + math.cos(i / 24 * 6.283 + t * 16) * (R if i % 2 else R - 5), cy + math.sin(i / 24 * 6.283 + t * 16) * (R if i % 2 else R - 5)) for i in range(24)]; d.polygon(P_, fill=(206, 216, 226), outline=NERO); d.ellipse((x - 7, cy - 7, x + 7, cy + 7), fill=ROS, outline=NERO); d.line((x, cy, x + math.cos(t * 16) * 15, cy + math.sin(t * 16) * 15), fill=GRIG2)
        for i in range(14): u = (t * 3 + i * .31) % 1; d.rectangle((x - u * (12 + i * 5), cy + 20 - u * 34 + 50 * u * u + i % 3, x - u * (12 + i * 5) + 1, cy + 21 - u * 34 + 50 * u * u + i % 3), fill=(GIALLO, ARANCIO, BIANCO)[i % 3])
    else:
        u = t - F[1][0]; V = [((24, 196), '?'), ((60, 176), '?'), ((96, 192), '?'), ((108, 210), '?')]
        for i, ((a, b), s) in enumerate(V):
            if u > .25 + i * .22: text(d, s, a, 124 - round(abs(math.sin(t * 6 + i)) * 5), GIALLO, 16, 'c', NERO); d.line((a, 140, a, b - 14), fill=GIALLO)
[ev('s1', .25 + i * .5, 'lama') for i in range(4)]; _b = fr('s1')[0][1][0]; ev('s1', _b, 'boom'); [ev('s1', _b + .25 + i * .22, 'sale', i * 3) for i in range(4)]
# ------------------------------------------------------------------ 2: la scheda
def s2(im, d, t, T, F):
    sfondo(im, d, (38, 98, 104), (48, 112, 116), t, 2); b = F[1][0]; n = 0 if t < b else min(86, int(86 * (t - b) / 2.7)); d.rectangle((24, 102, 130, 260), fill=LEG['m'], outline=NERO); d.rectangle((30, 112, 124, 254), fill=BIANCO, outline=NERO); d.rectangle((60, 97, 94, 110), fill=GRIGIO, outline=NERO); d.ellipse((72, 92, 82, 102), fill=GRIGIO, outline=NERO); sc = n * 12 / 3
    v = Image.new('RGB', (92, 140), BIANCO); q = ImageDraw.Draw(v)
    for i in range(86):
        y = 6 + i * 12 - max(0, n - 8) * 12
        if -12 < y < 140:
            q.rectangle((5, y, 13, y + 8), fill=BIANCO, outline=NERO); L = 30 + i * 17 % 38; q.line((19, y + 3, 19 + L, y + 3), fill=(150, 150, 166)); q.line((19, y + 6, 19 + L * .6, y + 6), fill=(196, 196, 206))
            if i < n: q.line((6, y + 4, 9, y + 7), fill=(40, 160, 80), width=2); q.line((9, y + 7, 15, y - 2), fill=(40, 160, 80), width=2)
    im.paste(v, (31, 113)); d = ImageDraw.Draw(im); socc(im, 152, 262, 2 if n >= 86 else 0, 3, True); d = ImageDraw.Draw(im)
    cartello(d, 148, 200, f'{n}', GIALLO, NERO, 16, GIALLO)
    if n >= 86: s = 0 if t > b + 2.85 else 4; q = Image.new('RGBA', (84, 26)); e = ImageDraw.Draw(q); e.rectangle((0, 0, 83, 25), outline=(40, 160, 80), width=3); text(e, 'OK', 42, 5, (40, 160, 80), 16, 'c'); paste(im, q.rotate(12, Image.NEAREST, expand=True), 34, 160 - s)
ev('s2', .1, 'pop'); _b = fr('s2')[0][1][0]; [ev('s2', _b + i * .09, 'spunta', i) for i in range(30)]; ev('s2', _b + 2.75, 'toc'); ev('s2', _b + 2.9, 'premio')
# ------------------------------------------------------------------ 3: bianca, e brilla
def s3(im, d, t, T, F):
    b = F[1][0] - .1
    if t < b:
        sfondo(im, d, (226, 170, 90), (236, 186, 110), t, 1); u = .7 * ease((t - .2) / 2); q = grande_amb(0, 0, .001 + u, False, (140, 150, 170)); paste(im, q, 2, 128); d = ImageDraw.Draw(im); x = 5 + 170 * u; y = 184 + 30 * math.sin(t * 9); d.line((x, y, x + 26, y + 34), fill=GRIG2, width=3); d.rectangle((x - 5, y - 15, x + 5, y + 15), fill=BIANCO, outline=NERO); socc(im, min(162, x + 34), 262, 2, 3, True); d = ImageDraw.Draw(im)
        d.rectangle((14, 104, 166, 118), fill=NERO, outline=BIANCO); d.rectangle((16, 106, 16 + int(148 * u), 116), fill=BIANCO); cartello(d, 142, 108, f'{int(u * 100 + .5)}%', GIALLO, NERO)
    else:
        im.paste((10, 10, 26), (0, 0, W, H)); stelline(d, t, 40, 130); d.rectangle((0, 236, W, H), fill=(22, 22, 36)); u = t - b; q = np.asarray(grande_amb(t, 0)).astype(float).copy(); buio = np.array([.28, .28, .42]); ban = (q[..., 0] > 235) & (q[..., 2] < 130) & (np.arange(104)[:, None] > 50) & (np.arange(104)[:, None] < 64); w = q[..., :3].copy(); q[..., :3] *= buio; xx = np.arange(176)[None]; fx = -20 + 210 * ((u * .7) % 1.15); luce = np.clip(1 - abs(xx - fx) / 60, .62, 1)[..., None] * np.ones((104, 1, 1)); q[ban, :3] = np.minimum(255, (w * luce * 1.25)[ban]); paste(im, Image.fromarray(q.astype('u1'), 'RGBA'), 2, 138); d = ImageDraw.Draw(im)
        for i in range(5): a = i * 37 % 160 + 8; g = math.sin(u * 7 + i * 2); g > .3 and (d.line((a - 4, 194, a + 4, 194), fill=BIANCO), d.line((a, 190, a, 198), fill=BIANCO))
        fx += 2; d.polygon([(fx - 3, H), (fx + 3, H), (fx + 30, 205), (fx - 30, 205)], outline=(70, 70, 60)); d.ellipse((fx - 6, 262, fx + 6, 270), fill=(255, 250, 190))
ev('s3', .2, 'vento'); ev('s3', 1.0, 'vento'); ev('s3', 2.2, 'premio'); _b = fr('s3')[0][1][0]; ev('s3', _b - .1, 'boom'); [ev('s3', _b + .2 + i * .3, 'sale', 12 + i * 2) for i in range(6)]
# ------------------------------------------------------------------ 4: sei modi
NOMI = ('BARELLA', 'CUCCHIAIO', 'SEDIA', 'TAVOLA', 'TELO', 'MATERASSO')
def modo(k):
    v = Image.new('RGB', (80, 48), ((250, 214, 140), (170, 220, 214), (244, 180, 160), (190, 200, 240), (200, 226, 160), (232, 190, 226))[k]); d = ImageDraw.Draw(v); m, l = GRIG2, (206, 216, 226)
    if k == 0: d.rounded_rectangle((12, 20, 68, 26), 2, fill=TEAL, outline=NERO); d.polygon([(12, 21), (20, 21), (30, 9), (24, 7)], fill=TEAL2, outline=NERO); d.line((24, 26, 50, 38), fill=m, width=2); d.line((54, 26, 28, 38), fill=m, width=2); [d.ellipse((x, 35, x + 7, 42), fill=NERO) for x in (23, 48)]
    if k == 1:
        for s in (-1, 1): y = 24 + s * 2; d.polygon([(8, y), (72, y), (72, y + s * 9), (60, y + s * 12), (20, y + s * 12), (8, y + s * 6)], fill=l, outline=NERO); [d.rectangle((x, min(y + s * 4, y + s * 8), x + 8, max(y + s * 4, y + s * 8)), fill=v.getpixel((1, 1)), outline=m) for x in (16, 34, 52)]
    if k == 2: d.rectangle((28, 4, 32, 40), fill=m, outline=NERO); d.rectangle((31, 7, 36, 24), fill=ARA, outline=NERO); d.rectangle((31, 24, 52, 29), fill=ARA, outline=NERO); d.line((50, 29, 50, 42), fill=NERO, width=2); d.ellipse((24, 34, 34, 44), fill=NERO); d.ellipse((27, 37, 31, 41), fill=GRIGIO); d.line((20, 6, 30, 6), fill=NERO, width=2); d.line((52, 24, 60, 24), fill=NERO, width=2)
    if k == 3: d.rounded_rectangle((6, 14, 74, 34), 6, fill=(250, 210, 50), outline=NERO); [d.rounded_rectangle((x, y, x + 7, y + 3), 1, fill=v.getpixel((1, 1)), outline=NERO) for x in (16, 30, 44, 58) for y in (16, 29)]; [d.line((x, 14, x, 34), fill=NERO, width=2) for x in (26, 54)]; d.line((26, 24, 54, 24), fill=NERO, width=2)
    if k == 4: d.polygon([(14, 12), (66, 12), (62, 36), (18, 36)], fill=(70, 120, 190), outline=NERO); [d.line((x, 12, x - 1, 36), fill=(110, 160, 220)) for x in (28, 40, 52)]; [d.arc((x - 6, y - 5, x + 6, y + 5), *((180, 360) if y < 20 else (0, 180)), fill=NERO, width=2) for x in (24, 40, 56) for y in (12, 36)]
    if k == 5: d.rounded_rectangle((8, 10, 72, 36), 5, fill=ROS, outline=NERO); [d.line((8 + i * 9, 11, 8 + i * 9, 35), fill=(150, 36, 56)) for i in range(1, 7)]; [d.line((10 + i * 9, 14, 13 + i * 9, 14), fill=(250, 140, 140)) for i in range(7)]; d.rectangle((70, 20, 76, 24), fill=NERO)
    return v
MODI = [modo(k) for k in range(6)]
def s4(im, d, t, T, F):
    sfondo(im, d, (60, 44, 88), (72, 54, 104), t); a, b = F[1]; W_ = [0, .15, .36, .53, .68, .8]; n = sum(t > a + (b - a) * w - .05 for w in W_)
    for k in range(6):
        x, y = 7 + k % 2 * 86, 97 + k // 2 * 56; d.rectangle((x - 1, y - 1, x + 80, y + 48), fill=(36, 26, 56), outline=(110, 90, 150))
        if k < n: u = min(1, (t - a - (b - a) * W_[k] + .05) / .15); im.paste(MODI[k], (x, y + round(6 * (1 - u)))); d.rectangle((x - 1, y - 1, x + 80, y + 48), outline=GIALLO if k == n - 1 else BIANCO); cartello(d, x + 40, y + 40, NOMI[k], BIANCO, NERO)
        else: text(d, str(k + 1), x + 40, y + 16, (110, 90, 150) if t < .8 + k * .15 else GIALLO, 16, 'c')
[ev('s4', .8 + i * .15, 'blip2', i) for i in range(6)]; _a, _b = fr('s4')[0][1]; [ev('s4', _a + (_b - _a) * w, 'moneta', i) for i, w in enumerate((0, .15, .36, .53, .68, .8))]; ev('s4', _b, 'premio')
# ------------------------------------------------------------------ 5: ossigeno
def bolle(d, x, y, t, n=10, w=40, h=80, c=CIANO):
    for i in range(n): u = (t * .7 + i * .618) % 1; r = 2 + i % 3; xx = x + (i * 37 % w - w / 2) * (.3 + u) + 3 * math.sin(t * 3 + i); yy = y - u * h; d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=c); d.point((xx - 1, yy - 1), fill=BIANCO)
def s5(im, d, t, T, F):
    b = F[1][0] - .1; d.rectangle((0, 0, W, H), fill=(206, 226, 230)); [d.line((x, 0, x, 240), fill=(188, 210, 216)) for x in range(0, W, 30)]; d.rectangle((0, 240, W, H), fill=(110, 122, 140)); d.line((0, 240, W, 240), fill=NERO)
    if t < b:
        d.rectangle((24, 150, 156, 212), fill=(240, 246, 248), outline=NERO)
        for i, x in enumerate((58, 122)): d.ellipse((x - 20, 161, x + 20, 201), fill=TEAL, outline=NERO); d.ellipse((x - 12, 169, x + 12, 193), fill=BIANCO, outline=NERO); d.ellipse((x - 5, 176, x + 5, 186), fill=NERO); text(d, 'O2', x, 203, NERO, 8, 'c'); bolle(d, x, 176, t + i * .3, 12, 50, 76, TEAL)
    else:
        u = t - b
        for i, x in enumerate((20, 52)):
            if u > .25 + i * .3: dy = -40 * (1 - ease((u - .25 - i * .3) / .2)); bombola(d, x, 128 + dy, 24, 110); text(d, 'O2', x + 12, 186 + dy, TEAL, 8, 'c')
        for i, x in enumerate((96, 122, 148)):
            if u > 1.7 + i * .28: dy = -40 * (1 - ease((u - 1.7 - i * .28) / .2)); bombola(d, x, 190 + dy, 15, 48, (190, 232, 226)); d.arc((x - 1, 176 + dy, x + 16, 192 + dy), 180, 360, fill=NERO, width=2)
        cartello(d, 48, 104, 'x2', GIALLO, NERO, 16) if u > .6 else None; cartello(d, 130, 156, 'x3', GIALLO, NERO, 16) if u > 2.4 else None
ev('s5', .1, 'soffio'); ev('s5', .9, 'soffio'); _b = fr('s5')[0][1][0]; [ev('s5', _b + q, 'toc', i) for i, q in enumerate((.3, .6, 1.75, 2.03, 2.31))]
# ------------------------------------------------------------------ 6: aspiratore
def s6(im, d, t, T, F):
    b = F[1][0]; c = b + .95
    if t < c:
        sfondo(im, d, (240, 196, 150), (248, 210, 168), t, 1); d.rectangle((0, 242, W, H), fill=(150, 104, 76)); q = ease((t - .2) / 1.5); d.rounded_rectangle((92, 176, 160, 236), 6, fill=(70, 120, 190), outline=NERO); d.rectangle((100, 184, 128, 222), fill=(210, 236, 244), outline=NERO); d.rectangle((134, 186, 152, 198), fill=NERO); text(d, 'ON' if int(t * 4) % 2 else '', 143, 188, VERDE, 8, 'c'); d.ellipse((135, 204, 151, 220), fill=BIANCO, outline=NERO); d.line((143, 212, 143 + 6 * math.cos(-2 + q * 2), 212 + 6 * math.sin(-2 + q * 2)), fill=ROS); d.arc((108, 160, 144, 190), 180, 360, fill=NERO, width=4)
        L = [(92, 210), (70, 222), (56, 196), (40, 206), (34, 232)]; d.line(L, fill=NERO, width=7); d.line(L, fill=(200, 230, 240), width=4); d.polygon([(26, 232), (44, 232), (50, 242), (18, 242)], fill=GRIG2, outline=NERO)
        for i in range(9): u = (t * 1.1 + i * .111) % 1; x = 4 + i * 9 if i < 3 else 50 + (i - 3) * 7; x += (34 - x) * ease(u); d.rectangle((x - 1, 244 - 4 * u, x + 1, 246 - 4 * u), fill=(250, 220, 130))
        if t > b + .1: [d.line((30 + k, 176, 110 + k, 256), fill=ROS, width=6) or d.line((110 + k, 176, 30 + k, 256), fill=ROS, width=6) for k in (0,)]; cartello(d, 90, 116, 'NO BRICIOLE', BIANCO, ROS)
    else:
        u = t - c; im.paste((14, 24, 60), (0, 0, W, H)); [d.line((0, y, W, y), fill=(20, 34, 78)) for y in range(0, H, 14)]; [d.line((x, 0, x, H), fill=(20, 34, 78)) for x in range(0, W, 14)]; lu, pi = (150, 190, 250), (44, 66, 130)
        d.polygon([(150, 262), (150, 210), (160, 176), (156, 130), (126, 106), (88, 104), (62, 122), (56, 142), (42, 166), (54, 172), (52, 182), (58, 186), (52, 194), (60, 210), (88, 216), (94, 262)], fill=pi, outline=lu); d.ellipse((72, 134, 80, 142), fill=lu)
        d.line([(50, 184), (92, 182), (112, 196), (118, 262)], fill=(10, 16, 40), width=13, joint='curve'); d.line([(50, 184), (92, 182), (112, 196), (118, 262)], fill=(240, 130, 140), width=9, joint='curve'); k = min(1, u / 1.7)
        P_ = [(100, 188), (90, 184), (106, 196), (80, 183)]
        for i, (x, y) in enumerate(P_):
            g = min(1, max(0, (k * 4.6 - i) / 1)); xx, yy = x + (18 - x) * g, y + (176 - y) * g
            if g < 1: d.ellipse((xx - 5, yy - 4, xx + 5, yy + 4), fill=(170, 210, 110), outline=NERO)
        d.line([(0, 160), (24, 178), (66, 182)], fill=NERO, width=6); d.line([(0, 160), (24, 178), (66, 182)], fill=(200, 236, 244), width=3)
        if k >= 1:
            for i in range(8): v = (t * 1.1 + i * .125) % 1; p = [(50, 184), (92, 182), (112, 196), (118, 262)]; L_ = [math.dist(a, c_) for a, c_ in zip(p, p[1:])]; s = v * sum(L_); j = 0
            for i in range(8):
                v = (t * 1.1 + i * .125) % 1; s = v * sum(L_)
                for (a, c_), l in zip(zip(p, p[1:]), L_):
                    if s <= l: x, y = a[0] + (c_[0] - a[0]) * s / l, a[1] + (c_[1] - a[1]) * s / l; d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=CIANO); break
                    s -= l
            cartello(d, 90, 112 - 8, 'RESPIRA', VERDE, NERO)
ev('s6', .2, 'aspira'); ev('s6', .95, 'aspira'); _b = fr('s6')[0][1][0]; ev('s6', _b + .1, 'errore'); [ev('s6', _b + 1.1 + i * .38, 'gorgo2') for i in range(0, 4, 2)]; ev('s6', _b + 2.7, 'premio')
# ------------------------------------------------------------------ 7: defibrillatore
def sagoma(d, x, y, k, c=(240, 196, 160)):
    d.ellipse((x - 7 * k, y, x + 7 * k, y + 14 * k), fill=c, outline=NERO); d.rounded_rectangle((x - 13 * k, y + 15 * k, x + 13 * k, y + 46 * k), int(5 * k), fill=c, outline=NERO); [d.rounded_rectangle((x + s * 16 * k - 3 * k, y + 17 * k, x + s * 16 * k + 3 * k, y + 44 * k), int(3 * k), fill=c, outline=NERO) for s in (-1, 1)]
    for px, py in ((-7, 20), (6, 33)): d.rounded_rectangle((x + px * k - 5 * k, y + py * k, x + px * k + 5 * k, y + py * k + 8 * k), 2, fill=BIANCO, outline=ROS); d.polygon([(x + px * k + 1, y + py * k + 1), (x + px * k - 2, y + py * k + 5), (x + px * k, y + py * k + 5), (x + px * k - 1, y + py * k + 8), (x + px * k + 3, y + py * k + 4), (x + px * k, y + py * k + 4)], fill=ROS)
def s7(im, d, t, T, F):
    b = F[1][0] - .1; sfondo(im, d, (150, 44, 62), (166, 56, 74), t)
    if t < b:
        d.rounded_rectangle((26, 112, 154, 250), 10, fill=(250, 206, 60), outline=NERO); d.rounded_rectangle((32, 118, 148, 244), 8, fill=(236, 180, 40)); d.arc((62, 96, 118, 126), 180, 360, fill=NERO, width=6); d.rectangle((40, 128, 140, 184), fill=(12, 26, 34), outline=NERO); L = []
        for x in range(42, 139): p = (x - t * 60) % 34; L.append((x, 158 - (22 if 14 < p < 17 else -10 if 17 <= p < 20 else 5 if 5 < p < 9 else 0)))
        d.line(L, fill=VERDE, width=2); r = 14 + int(t * 6) % 2; d.ellipse((90 - r, 212 - r, 90 + r, 212 + r), fill=ROS, outline=NERO); d.polygon([(93, 202), (84, 214), (90, 214), (87, 223), (97, 210), (91, 210)], fill=BIANCO); d.ellipse((46, 204, 60, 218), fill=VERDE, outline=NERO); d.ellipse((120, 204, 134, 218), fill=BIANCO, outline=NERO)
    else:
        u = t - b; d.rectangle((8, 98, 104, 258), fill=(250, 230, 210), outline=NERO); d.rectangle((112, 98, 172, 258), fill=(210, 236, 240), outline=NERO); sagoma(d, 56, 110, 2.6)
        if u > .45: sagoma(d, 142, 150 + round(20 * (1 - ease((u - .45) / .2))), 1.55)
        cartello(d, 56, 246, 'GRANDI', BIANCO, NERO); cartello(d, 142, 246, 'BIMBI', BIANCO, NERO)
[ev('s7', .1 + i * .566, 'bip') for i in range(4)]; _b = fr('s7')[0][1][0]; ev('s7', _b - .1, 'boom'); ev('s7', _b + .4, 'premio')
# ------------------------------------------------------------------ 8: ghiaccio istantaneo
def s8(im, d, t, T, F):
    b = F[1][0] + .15; u = t - b; fr_ = max(0, min(1, u / 1.2)); sfondo(im, d, (250, 150, 90) if u < 0 else (70, 140, 210), (255, 170, 110) if u < 0 else (90, 160, 226), t, 2); sq = 1 if u < 0 else 1 - .35 * math.exp(-u * 7) * abs(math.cos(u * 22)); w, h = 52 + (1 - sq) * 30, 58 * sq; cy = 236 - h; d.rectangle((0, 238, W, H), fill=(120, 80, 64) if u < 0 else (60, 90, 150)); c = (235, 240, 246) if u < 0 else (150, 216, 246)
    d.rounded_rectangle((90 - w, cy, 90 + w, 236), 8, fill=c, outline=NERO); d.rectangle((90 - w + 2, cy + 6, 90 + w - 2, cy + 11), fill=(90, 130, 200)); [d.line((90 - w + 6 + i * 9, cy, 90 - w + 6 + i * 9, cy + 3), fill=NERO) for i in range(int(w * 2 / 9))]; text(d, 'GHIACCIO', 90, int(cy + h / 2), (60, 100, 180), 8, 'c')
    if u < 0: text(d, 'tiepido', 90, int(cy + h / 2) + 12, (200, 100, 60), 8, 'c')
    py = 112 if u < -.25 else (112 + 54 * ((u + .25) / .25) ** 2 if u < 0 else 166 - 50 * ease(u / .5)); x = 90 + (0 if u > -.25 else round(math.sin(t * 12) * 1.5))
    if u < 1.1: d.rectangle((x - 12, 92 if py < 120 else py - 30, x + 12, py - 8), fill=ARA); d.rectangle((x - 13, py - 14, x + 13, py - 8), fill=(250, 240, 150), outline=NERO); d.rounded_rectangle((x - 18, py - 9, x + 18, py + 14), 5, fill=(240, 190, 150), outline=NERO); [d.line((x - 9 + i * 9, py + 3, x - 9 + i * 9, py + 13), fill=(170, 110, 90)) for i in range(3)]; d.rounded_rectangle((x - 20, py - 4, x - 10, py + 5), 3, fill=(240, 190, 150), outline=NERO)
    if 0 < u < .5: scintille(d, 90, cy, u * .4, 14, BIANCO, 360); cartello(d, 90, 104, 'POM!', BIANCO, ROS, 16)
    if u > .3:
        for i in range(16): v = (t * .5 + i * .0625) % 1; xx = (i * 47) % 176 + 3 * math.sin(t * 2 + i); yy = 96 + v * 140; d.line((xx - 2, yy, xx + 2, yy), fill=BIANCO); d.line((xx, yy - 2, xx, yy + 2), fill=BIANCO)
        for i in range(10): x_ = 90 - w + 8 + i * 10; L = (6 + i * 7 % 9) * fr_; d.polygon([(x_ - 3, 236), (x_ + 3, 236), (x_, 236 + L)], fill=CIANO)
    if u > 1.2: cartello(d, 90, 130, 'BRRR!', CIANO, NERO, 16)
_b = fr('s8')[0][1][0] + .15; ev('s8', _b - .3, 'caduta'); ev('s8', _b, 'pugno'); ev('s8', _b + .3, 'gelo'); ev('s8', _b + 1.1, 'gelo')
# ------------------------------------------------------------------ 9: il pappagallo
PAP = ["....vvvv....", "...vvvvvv...", "...vwkvvvv..", ".oowwwvvvv..", ".ookvvvvvvv.", "..o.vvrvvvv.", "....vvrrvvbb", "....vvrrrvbb", "....vyvrrbbb", ".....yyvvbb.", "......yyb...", "......n.nb..", "........bb..", ".........b.."]
def s9(im, d, t, T, F):
    sfondo(im, d, (120, 190, 140), (134, 204, 154), t, 1); d.rectangle((0, 236, W, H), fill=(226, 226, 232)); d.rectangle((0, 236, W, 240), fill=GRIGIO); b = F[1][0] + .1; k = F[0][1] - .75
    if t > .7:
        y = 232; d.ellipse((12, y - 30, 78, y), fill=(206, 216, 226), outline=NERO); d.ellipse((20, y - 27, 70, y - 9), fill=(110, 124, 144), outline=NERO); d.rounded_rectangle((70, y - 20, 92, y - 11), 3, fill=(206, 216, 226), outline=NERO); d.line((20, y - 6, 40, y - 2), fill=BIANCO); cartello(d, 46, 250, 'PADELLA', BIANCO, NERO)
    if k < t < b:
        q = spr(PAP, dict(P, v=(50, 190, 80), r=ROS, b=BLU2, y=GIALLO, o=(240, 180, 60), n=NERO)); q = q.resize((q.width * 5, q.height * 5), 0); paste(im, q, 106, 156 - round(abs(math.sin(t * 12)) * 6)); d = ImageDraw.Draw(im)
    elif t >= b:
        u = t - b; X = 138; d.rounded_rectangle((X - 20, 178, X + 22, 234), 9, fill=(226, 240, 246), outline=NERO); d.polygon([(X - 18, 188), (X - 2, 180), (X - 14, 154), (X - 30, 162)], fill=(226, 240, 246), outline=NERO); d.ellipse((X - 32, 152, X - 12, 166), fill=(140, 170, 190), outline=NERO); d.arc((X + 6, 158, X + 30, 190), 180, 90, fill=NERO, width=3); [d.line((X + 8, y, X + 18, y), fill=GRIG2) for y in range(194, 230, 8)]
        for i in range(16): v = u * 1.3 + i * .02; x = X + (i - 8) * 8 * min(1.4, v * 2) + 4 * math.sin(t * 5 + i); y = 180 - 70 * v + 60 * v * v - i % 4 * 9; (v < 1.7) and d.polygon([(x - 2, y - 5), (x + 2, y), (x - 1, y + 6)], fill=((50, 190, 80), ROS, BLU2, GIALLO)[i % 4])
        cartello(d, 130, 250, 'PAPPAGALLO', BIANCO, NERO)
ev('s9', .7, 'clang2'); ev('s9', fr('s9')[0][0][1] - .75, 'squawk'); ev('s9', fr('s9')[0][1][0] - .2, 'squawk'); ev('s9', fr('s9')[0][1][0] + .1, 'pop'); ev('s9', fr('s9')[0][1][0] + .2, 'premio')
EFFETTI_MIEI['clang2'] = lambda P, Z, t, p: (P(t, 1480, .2, .07, .25, dec=.07), P(t + .09, 1180, .2, .05, .25, dec=.07))
# ------------------------------------------------------------------ 10: il naso elettronico
GAS = ["...gggg...", "..gggggg..", ".ggwwgwwg.", ".ggwkgwkg.", ".gggggggg.", ".ggkkkkgg.", ".gggggggg.", ".gggggggg.", ".g.gg.gg.g"]
def s10(im, d, t, T, F):
    b = F[1][0]; d.rectangle((0, 0, W, H), fill=(74, 58, 84)); [d.rectangle((x, 0, x + 8, 236), fill=(82, 66, 94)) for x in range(0, W, 18)]; d.rectangle((0, 236, W, H), fill=(110, 74, 62)); d.line((0, 236, W, 236), fill=NERO); d.rectangle((118, 168, 168, 236), fill=(60, 56, 66), outline=NERO); d.rectangle((124, 186, 162, 226), fill=(40, 20, 24), outline=NERO); d.rectangle((138, 92, 148, 168), fill=(60, 56, 66), outline=NERO)
    for i in range(5): h = 10 + 8 * abs(math.sin(t * 9 + i * 1.7)); x = 128 + i * 7; d.polygon([(x - 4, 225), (x + 4, 225), (x, 225 - h)], fill=ARANCIO if i % 2 else GIALLO)
    if t > b:
        for i in range(6):
            a = min(1, (t - b) / .8); x = 20 + (i * 53 + t * 9) % 140; y = 112 + (i * 37) % 76 + 6 * math.sin(t * 2 + i); q = spr(GAS, dict(g=(150, 130, 190), w=BIANCO, k=NERO)); q = q.resize((20, 18), 0)
            if int(t * 12 + i) % 3 or a == 1: arr = np.array(q); arr[..., 3] = np.where((np.add.outer(np.arange(18), np.arange(20)) % 2 == 0) | (arr[..., 0] > 200), arr[..., 3], 0); paste(im, Image.fromarray(arr), x, y)
    socc(im, 52, 262, 0, 5); d = ImageDraw.Draw(im); z = t > b + .9; X, Y = 84, 190; d.line((66, 234, X + 6, Y + 36), fill=NERO, width=2); d.rounded_rectangle((X - 12, Y - 4, X + 22, Y + 40), 5, fill=(250, 206, 60), outline=NERO); d.rectangle((X - 7, Y + 4, X + 17, Y + 16), fill=(30, 50, 50), outline=NERO); text(d, 'CO' if z or int(t * 2) % 2 else '--', X + 6, Y + 7, ROS if z else VERDE, 8, 'c'); d.ellipse((X - 2, Y + 21, X + 12, Y + 35), fill=(ROS if int(t * 8) % 2 else (110, 30, 40)) if z else (90, 80, 60), outline=NERO)
    if z:
        for i in range(3): r = 22 + (t * 40 + i * 12) % 36; d.arc((X + 5 - r, Y + 18 - r, X + 5 + r, Y + 18 + r), 200, 340, fill=ROS)
        cartello(d, 90, 106, 'BIP BIP', BIANCO, ROS, 16) if int(t * 5) % 3 else None
ev('s10', .2, 'blip2'); _b = fr('s10')[0][1][0]; ev('s10', _b, 'vento'); [ev('s10', _b + .9 + i * .25, 'bip') for i in range(8)]
# ------------------------------------------------------------------ 11: la squadra
def s11(im, d, t, T, F):
    b = F[1][0]; im.paste(sfuma(W, H, [(250, 190, 110), (250, 220, 150), (254, 240, 200)]), (0, 0)); [d.polygon([(90, 200), (90 + math.cos(a) * 260, 200 + math.sin(a) * 260), (90 + math.cos(a + .16) * 260, 200 + math.sin(a + .16) * 260)], fill=(255, 232, 160)) for a in [i * .393 + t * .15 for i in range(16)]]; d.rectangle((0, 240, W, H), fill=(110, 150, 110)); C_ = ((70, 46, 40), (30, 24, 34), (200, 150, 80), (150, 84, 50), (210, 210, 214)); K = ((240, 190, 150), (206, 146, 112), (150, 100, 76), (240, 200, 166))
    if t > b + .4:
        n = int(60 * min(1, (t - b - .4) / 2))
        for i in range(n): r_ = i // 12; x = 8 + i % 12 * 15 + (r_ % 2) * 6; y = 158 + r_ * 17; socc(im, x, y + (int(t * 6 + i) % 2), 2 if (i + int(t * 3)) % 5 == 0 else 0, 2 if r_ > 2 else 1 + (r_ > 0), i % 2 == 0, C_[i % 5], K[i % 4])
    for i, x in enumerate((38, 90, 142)): u = ease((t - .1 - i * .15) / .5); socc(im, x + (-1 if i < 2 else 1) * 120 * (1 - u), 262, (int(t * 8) % 2 if u < 1 else (2 if t > b and i == 1 else 0)), 5, i == 2, C_[i], K[i])
    d = ImageDraw.Draw(im)
    if t > b + .6: n = int(25000 * min(1, (t - b - .6) / 1.9)); cartello(d, 90, 106, f'{n // 1000}.{n % 1000:03d}' + ('+' if n >= 25000 else ''), GIALLO, NERO, 16, GIALLO)
[ev('s11', .1 + i * .15, 'passo', i) for i in range(5)]; ev('s11', .8, 'premio'); _b = fr('s11')[0][1][0]; [ev('s11', _b + .6 + i * .12, 'pianta', i) for i in range(16)]; ev('s11', _b + 2.6, 'premio')
# ------------------------------------------------------------------ 12: e la prossima?
def s12(im, d, t, T, F):
    f = F[1][1] + .1; garage(im, d, t); b = F[1][0]
    if t > f: paste(im, grande_amb(t, 0), 2 - round(180 * (1 - ease((t - f) / .5))), 142); return
    sel = int(t / .4) % 3
    for k in range(3):
        x, y = 6 + k * 58, 150; c = ((70, 130, 200), (190, 90, 120), (90, 160, 110))[k]; d.rectangle((x, y, x + 52, y + 88), fill=c, outline=NERO); [d.line((x + 1, yy, x + 51, yy), fill=tuple(int(q * .8) for q in c)) for yy in range(y + 10, y + 88, 10)]; a = 14 * abs(math.sin(t * 5)) if k == sel else 0; d.rectangle((x + 2, y + 88 - a, x + 50, y + 87), fill=NERO) if a > 1 else None; a > 8 and [d.rectangle((x + 20 + s * 10, y + 80, x + 23 + s * 10, y + 82), fill=GIALLO) for s in (0, 1)]; grande(im, '?', x + 26, y + 20 - (3 if k == sel else 0), 4, GIALLO if k == sel else BIANCO, 2, 'c'); d.rectangle((x, y, x + 52, y + 88), outline=GIALLO if k == sel else NERO)
[ev('s12', i * .4, 'blip2', i) for i in range(11)]; ev('s12', fr('s12')[0][1][1] + .1, 'vento')
