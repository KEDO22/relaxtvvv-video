from comune import *
MAL = dict(c=(230, 170, 90), j=(90, 90, 120), h=(120, 70, 40))
# ---------------------------------------------------------------- D: la guardia medica
def camera(im, d, t, g=152):
    stanza(d, (70, 66, 116), (62, 58, 106), (80, 58, 70), g); d.rectangle((226, 54, 290, 106), fill=(16, 20, 52), outline=LEG['l'], width=2); d.ellipse((262, 62, 278, 78), fill=(250, 240, 200)); d.ellipse((257, 60, 272, 75), fill=(16, 20, 52)); [d.point((234 + i * 9 % 40, 62 + i * 13 % 38), fill=BIANCO) for i in range(7)]; d.line((258, 54, 258, 106), fill=LEG['l'])
def d1(im, d, t, T, F):
    b = F[1][0]
    if t < b: citta(im, d, t, 'notte', 0); d.rectangle((90, 62, 230, 150), fill=(150, 130, 120), outline=NERO); cartello(d, 160, 68, 'MEDICO', BIANCO, (60, 90, 150)); u = ease((t - .8) / 1); d.rectangle((126, 90, 194, 150), fill=(255, 232, 170), outline=NERO); [d.rectangle((126, 90 + i * 6, 194, 94 + i * 6), fill=GRIGIO, outline=GRIG2) for i in range(int(10 * u))]; u >= 1 and cartello(d, 160, 116, 'CHIUSO', BIANCO, ROS, 16); ora_(d, 'ORE 20:00')
    else: camera(im, d, t); letto(im, 40, 160, t, 2, h=(120, 70, 40)); d = ImageDraw.Draw(im); g = ease((t - b) / 1.4); d.rounded_rectangle((188, 62, 200, 126), 6, fill=BIANCO, outline=NERO); d.ellipse((183, 120, 205, 142), fill=ROS, outline=NERO); d.rectangle((192, 122 - 48 * g, 196, 124), fill=ROS); text(d, '39', 218, 84, GIALLO, 16, 'c', NERO) if False else None; telefono(d, 256, 134, '?'); cartello(d, 166, 72, '38,5', GIALLO, NERO) if g > .9 else None
ev('d1', .8, 'sega'); ev('d1', 1.8, 'toc'); ev('d1', fr('d1')[0][1][0], 'sale', 3); ev('d1', fr('d1')[0][1][0] + 1.2, 'errore')
def d2(im, d, t, T, F):
    b = F[1][0]; citta(im, d, t, 'notte', 0)
    if t < b: d.rectangle((96, 62, 224, 150), fill=(70, 96, 150), outline=NERO); d.rectangle((96, 62, 224, 82), fill=(36, 48, 96), outline=NERO); text(d, 'GUARDIA MEDICA', 161, 69, GIALLO, 8, 'c'); d.rectangle((134, 90, 186, 149), fill=(255, 232, 170), outline=NERO); dottore(im, 160, 150, 2 if int(t * 3) % 3 == 0 else 0, 4); [pers(im, 40 + i * 236, 160, **MAL, k=2, flip=i == 1) for i in (0, 1)]
    else:
        d.ellipse((34, 54, 106, 126), fill=(250, 240, 200)); d.ellipse((16, 46, 84, 114), fill=(20, 24, 62)); dottore(im, 160, 160, 0, 5); d = ImageDraw.Draw(im); t > b + 1.3 and (d.rectangle((212, 62, 290, 138), fill=BIANCO, outline=NERO), d.rectangle((212, 62, 290, 78), fill=ROS, outline=NERO), text(d, 'FESTA', 252, 67, BIANCO, 8, 'c'), text(d, '1', 252, 92, ROS, 16, 'c'), [d.rectangle((222 + i * 12, 122 + i * 7 % 10, 225 + i * 12, 125 + i * 7 % 10), fill=(GIALLO, VERDE, AZZ)[i % 3]) for i in range(5)])
ev('d2', .1, 'vento'); ev('d2', fr('d2')[0][1][0], 'moneta', 2); ev('d2', fr('d2')[0][1][0] + 1.3, 'premio')
def d3(im, d, t, T, F):
    piatto(d, (52, 90, 150), (60, 100, 162), t, 1); a, z = F[0]; q0 = a + (z - a) * .42; n = sum(t > q0 + i * (z - q0) / 6 for i in range(6)); grande(im, '116117'[:n], 160, 74, 5, GIALLO, 3, 'c') if n else None; d = ImageDraw.Draw(im); t > F[1][0] and cartello(d, 160, 142, 'GRATIS', VERDE, NERO, 16, VERDE)
_a, _z = fr('d3')[0][0]; [ev('d3', _a + (_z - _a) * .42 + i * (_z - _a) * .58 / 6, 'tasto', (0, 0, 3, 0, 0, 4)[i]) for i in range(6)]; ev('d3', fr('d3')[0][1][0], 'premio')
def d4(im, d, t, T, F):
    stanza(d, (226, 236, 240), (216, 228, 234), (150, 130, 120)); dottore(im, 62, 160, 2 if int(t * 2) % 3 == 0 else 0, 6); d = ImageDraw.Draw(im); q = (F[0][0] + 1.2, F[0][0] + 2.2, F[1][0], F[1][0] + 1.6, F[2][0]); S = ('ASCOLTA', 'VISITA', 'RICETTA', 'CERTIF.', 'OSPED.')
    for k in range(5):
        if t > q[k]:
            x, y = 118 + k % 3 * 66, 58 + k // 3 * 52; d.rounded_rectangle((x, y, x + 60, y + 46), 4, fill=((120, 180, 220), (240, 160, 150), (170, 220, 150), (240, 210, 120), (200, 170, 230))[k], outline=NERO); cx = x + 30
            if k == 0: d.arc((cx - 9, y + 4, cx + 9, y + 26), 180, 420, fill=NERO, width=3); squilli(d, cx, y + 17, t, BIANCO, 1)
            elif k == 1: d.arc((cx - 12, y + 2, cx + 12, y + 24), 0, 180, fill=NERO, width=2); d.ellipse((cx - 5, y + 20, cx + 5, y + 30), fill=GRIGIO, outline=NERO)
            elif k == 2: icona2(d, cx, y + 16, 'foglio', 1)
            elif k == 3: d.rectangle((cx - 12, y + 6, cx + 12, y + 28), fill=BIANCO, outline=NERO); d.ellipse((cx + 2, y + 16, cx + 10, y + 24), fill=ROS); [d.line((cx - 9, y + 10 + i * 4, cx + 4, y + 10 + i * 4), fill=GRIG2) for i in range(3)]
            else: icona(d, cx, y + 18, 'H')
            text(d, S[k][:7], cx + 1, y + 35, NERO, 8, 'c')
_f = fr('d4')[0]; [ev('d4', v, 'moneta', i) for i, v in enumerate((_f[0][0] + 1.2, _f[0][0] + 2.2, _f[1][0], _f[1][0] + 1.6, _f[2][0]))]
def d5(im, d, t, T, F):
    b = F[1][0]; a, z = F[0]; piatto(d, (40, 44, 84), (46, 52, 96), t)
    if t < b:
        for k, q in enumerate((a + .5, a + 1.5, a + 2.6)):
            x = 10 + k * 103
            if t > q:
                d.rounded_rectangle((x, 56, x + 94, 158), 5, fill=((120, 180, 220), (170, 220, 180), (246, 200, 140))[k], outline=NERO)
                if k == 0: telefono(d, x + 47, 102, '...'); squilli(d, x + 47, 102, t, BIANCO, 2)
                elif k == 1: d.rectangle((x + 46, 122, x + 84, 130), fill=TEAL, outline=NERO); d.rectangle((x + 50, 130, x + 54, 142), fill=GRIG2); d.rectangle((x + 76, 130, x + 80, 142), fill=GRIG2); dottore(im, x + 26, 142, k=3); d = ImageDraw.Draw(im)
                else: d.rectangle((x + 42, 96, x + 84, 142), fill=(250, 232, 200), outline=NERO); d.polygon([(x + 36, 96), (x + 90, 96), (x + 63, 74)], fill=(200, 92, 66), outline=NERO); d.rectangle((x + 56, 116, x + 70, 142), fill=LEG['d'], outline=NERO); dottore(im, x + 22, 142, int(t * 6) % 2, 3); d = ImageDraw.Draw(im)
                text(d, ('TELEFONO', 'STUDIO', 'A CASA')[k], x + 48, 146, NERO, 8, 'c')
    else:
        s = int(t * 9) % 2; dottore(im, 92, 160, 2 if s else 0, 5); pers(im, 228, 160, k=5, flip=True, posa=0 if s else 2, **MAL); d = ImageDraw.Draw(im)
        for x, tx in ((110, 'NO!'), (210, 'VENGA!')): on = (tx == 'NO!') == bool(int(t * 3) % 2); on and (d.rounded_rectangle((x - 34, 58, x + 34, 82), 6, fill=BIANCO, outline=NERO), text(d, tx, x + 1, 62, ROS, 16 if len(tx) < 4 else 8, 'c'))
_a = fr('d5')[0][0][0]; [ev('d5', _a + q, 'pianta', i * 2) for i, q in enumerate((.5, 1.5, 2.6))]; [ev('d5', fr('d5')[0][1][0] + i * .33, 'blip2', i) for i in range(6)]
def libro(d, x, y, t, righe_=(), n=9):
    d.polygon([(x - 80, y), (x, y + 8), (x + 80, y), (x + 80, y + 76), (x, y + 86), (x - 80, y + 76)], fill=(120, 40, 50), outline=NERO); d.polygon([(x - 75, y - 3), (x, y + 5), (x, y + 80), (x - 75, y + 71)], fill=(250, 244, 226), outline=NERO); d.polygon([(x + 75, y - 3), (x, y + 5), (x, y + 80), (x + 75, y + 71)], fill=(250, 244, 226), outline=NERO); [d.line((x - 66, y + 10 + i * 8, x - 10, y + 14 + i * 8), fill=GRIGIO) for i in range(7)]
def d6(im, d, t, T, F):
    piatto(d, (90, 64, 54), (100, 72, 60), t, 2); libro(d, 160, 64, t); d = ImageDraw.Draw(im); b = F[1][0]; u = ease((t - b) / 1.5)
    for i, s in enumerate(('AL PIÙ', 'PRESTO')):
        if t > b: d.rectangle((168, 78 + i * 20, 168 + int(58 * u), 92 + i * 20), fill=GIALLO); text(d, s, 200, 82 + i * 20, NERO, 8, 'c')
    [d.line((170, 122 + i * 7, 224, 120 + i * 7), fill=GRIGIO) for i in range(2)]; pers
ev('d6', .1, 'pagina'); ev('d6', fr('d6')[0][1][0], 'sale', 5); ev('d6', fr('d6')[0][1][0] + .5, 'sale', 8)
def d7(im, d, t, T, F):
    b = F[1][0]
    if t < b: piatto(d, (60, 66, 110), (68, 74, 122), t); dottore(im, 96, 164, 0, 6); grande(im, 'SEMPRE?', 216, 66, 2, BIANCO, 2, 'c'); t > 1.6 and grande(im, 'NO', 216, 96, 5, ROS, 3, 'c')
    else:
        d.rectangle((0, 0, 158, H), fill=(40, 60, 100)); dottore(im, 60, 164, 0, 5); d = ImageDraw.Draw(im); telefono(d, 112, 108, 'OK'); v = Image.new('RGB', (W, H)); q = ImageDraw.Draw(v); camera(v, q, t); im.paste(v.crop((160, 0, 320, H)), (160, 0)); letto(im, 172, 164, t, 2, h=(120, 70, 40)); d = ImageDraw.Draw(im); d.line((159, 0, 159, H), fill=NERO, width=3)
        for i in range(3): u = (t * .5 + i * .33) % 1; text(d, 'z', 206 + int(u * 24) + i * 3, int(112 - u * 50), BIANCO, 8)
        d.rectangle((122, 84, 126, 88), fill=VERDE); [d.line((136 + i * 8, 96 - i * 2, 142 + i * 8, 96 - i * 2), fill=CIANO, width=2) for i in range(4) if (int(t * 8) - i) % 5]
ev('d7', 1.6, 'boom'); ev('d7', fr('d7')[0][1][0], 'squillo'); ev('d7', fr('d7')[0][1][0] + 2.5, 'premio')
def d8(im, d, t, T, F):
    b = F[1][0]; u = ease(t / 4.4); citta(im, d, t, 'notte', 0); x = 210; d.rectangle((x, 84, x + 84, 150), fill=(230, 196, 150), outline=NERO); d.polygon([(x - 8, 84), (x + 92, 84), (x + 42, 54)], fill=(200, 92, 66), outline=NERO); porta(d, x + 30, 150, 24, 44, LEG['d'], ease((t - 3.9) / .5)); d.rectangle((x + 62, 98, x + 76, 114), fill=LUCE, outline=NERO); d.rectangle((x + 8, 98, x + 22, 114), fill=LUCE, outline=NERO)
    dx = 30 + 176 * u; dottore(im, dx, 158, int(t * 7) % 2 if u < 1 else 0, 4); d = ImageDraw.Draw(im); d.rectangle((dx + 12, 144, dx + 28, 156), fill=(90, 50, 40), outline=NERO); d.rectangle((dx + 17, 141, dx + 23, 144), outline=NERO); d.rectangle((dx + 18, 148, dx + 22, 150), fill=BIANCO); d.polygon([(dx + 14, 134), (dx + 90, 118), (dx + 90, 156)], outline=(90, 90, 110)) if u < 1 else None; t > b + 1 and timbro(im, 110, 88, 'OBBLIGO', ROS, 8)
[ev('d8', .2 + i * .25, 'passo', i) for i in range(17)]; ev('d8', fr('d8')[0][1][0] + 1, 'martello'); ev('d8', fr('d8')[0][1][0] + 1.05, 'boom')
def martello(d, x, y, a):
    c, s = math.cos(a), math.sin(a); R = lambda p, q: (x + p * c - q * s, y + p * s + q * c); d.line([R(0, 0), R(46, 0)], fill=LEG['m'], width=6); d.polygon([R(40, -16), R(62, -16), R(62, 16), R(40, 16)], fill=LEG['d'], outline=NERO); d.polygon([R(38, -20), R(64, -20), R(64, -14), R(38, -14)], fill=GIALLO, outline=NERO); d.polygon([R(38, 14), R(64, 14), R(64, 20), R(38, 20)], fill=GIALLO, outline=NERO)
def albergo(im, d, t, mal=True):
    citta(im, d, t, 'notte', 0); d.rectangle((70, 58, 250, 150), fill=(190, 120, 110), outline=NERO); d.rectangle((64, 52, 256, 60), fill=(110, 60, 70), outline=NERO); cartello(d, 160, 64, 'ALBERGO', GIALLO, (60, 30, 40)); d.rectangle((146, 126, 174, 150), fill=LEG['d'], outline=NERO)
    for i in range(6):
        x = 82 + i % 3 * 58; y = 80 + i // 3 * 34; y -= 0; d.rectangle((x, y, x + 34, y + 24), fill=LUCE, outline=NERO); cx = x + 17; w = round(math.sin(t * 5 + i)); i // 3 == 1 and i % 3 == 1 and None; d.ellipse((cx - 8 + w, y + 4, cx + 8 + w, y + 20), fill=(190, 214, 130), outline=NERO); d.pieslice((cx - 9 + w, y + 2, cx + 8 + w, y + 18), 180, 360, fill=((70, 46, 40), (200, 150, 80), (30, 24, 34))[i % 3]); d.rectangle((cx - 4 + w, y + 11, cx - 3 + w, y + 12), fill=NERO); d.rectangle((cx + 3 + w, y + 11, cx + 4 + w, y + 12), fill=NERO); d.arc((cx - 4 + w, y + 14, cx + 4 + w, y + 20), 180, 360, fill=NERO)
def d9(im, d, t, T, F):
    b, c = F[1][0], F[2][0]
    if b < t < c + .2: albergo(im, d, t); return
    d.rectangle((0, 0, W, H), fill=(84, 66, 104)); [d.rectangle((x, 0, x + 3, H), fill=(94, 76, 116)) for x in range(0, W, 24)]
    if t <= b:
        d.polygon([(40, 92), (280, 92), (160, 54)], fill=(226, 220, 206), outline=NERO); d.rectangle((40, 92, 280, 98), fill=(226, 220, 206), outline=NERO); [d.rectangle((54 + i * 40, 98, 68 + i * 40, 150), fill=(240, 236, 224), outline=NERO) for i in range(6)]; d.rectangle((34, 150, 286, 158), fill=(226, 220, 206), outline=NERO); d.line((160, 62, 160, 84), fill=NERO); d.line((146, 68, 174, 68), fill=NERO); [d.arc((x - 7, 68, x + 7, 82), 0, 180, fill=NERO) for x in (146, 174)]
    else:
        u = t - c; k = 2.0; a = -1.0 + (.85 * min(1, max(0, (u - k) / .12)) if u < k + .4 else .85); d.rectangle((150, 146, 236, 156), fill=LEG['m'], outline=NERO); d.rectangle((130, 156, 260, 166), fill=LEG['d'], outline=NERO); martello(d, 150, 152, a - .1); dottore(im, 60, 164, 0, 5); u > k + .1 and timbro(im, 236, 84, 'CONDANNATO', ROS, 6, 8 if False else 8); d = ImageDraw.Draw(im); scintille(d, 206, 142, u - k - .1, 12, GIALLO, 200)
_f = fr('d9')[0]; ev('d9', .1, 'boom'); ev('d9', _f[1][0], 'vento'); [ev('d9', _f[1][0] + .4 + i * .3, 'gorgo2' if i % 3 == 0 else 'blip2', i) for i in range(6)]; ev('d9', _f[2][0] + 2.1, 'martello'); ev('d9', _f[2][0] + 2.15, 'boom')
def d10(im, d, t, T, F):
    d.rectangle((0, 0, W, H), fill=(84, 66, 104)); [d.rectangle((x, 0, x + 3, H), fill=(94, 76, 116)) for x in range(0, W, 24)]; b = F[1][0]; dottore(im, 52, 164, 0, 5); d = ImageDraw.Draw(im); d.rounded_rectangle((84, 62, 200, 94), 6, fill=BIANCO, outline=NERO); d.polygon([(90, 94), (102, 94), (78, 110)], fill=BIANCO); text(d, 'CHIAMI IL 112', 143, 74, NERO, 8, 'c'); u = t - 2.2
    if u > 0: k = min(1, u / .15); d.line((84, 62, 84 + 116 * k, 62 + 32 * k), fill=ROS, width=5); d.line((200, 62, 200 - 116 * k, 62 + 32 * k), fill=ROS, width=5)
    a = -.95 + .85 * min(1, max(0, (t - b - .3) / .12)); d.rectangle((226, 150, 300, 158), fill=LEG['m'], outline=NERO); martello(d, 222, 154, a - .1)
ev('d10', .2, 'squillo'); ev('d10', 2.2, 'errore'); ev('d10', fr('d10')[0][1][0] + .4, 'martello')
def d11(im, d, t, T, F):
    a, b, c = F[0][0], F[1][0], F[2][0]; d.rectangle((0, 0, W, H), fill=(18, 20, 50)); n = conta(t, .2, 2.4, 100)
    for i in range(n):
        x, y = 12 + i % 20 * 15, 62 + i // 20 * 21; on = i == 47 and t > c; k = (250, 214, 120) if on else (66, 70, 120); d.rectangle((x, y, x + 10, y + 9), fill=k); d.polygon([(x - 2, y), (x + 12, y), (x + 5, y - 6)], fill=(226, 110, 80) if on else (50, 54, 98)); on and int(t * 5) % 4 and d.rectangle((x - 4, y - 9, x + 14, y + 12), outline=GIALLO)
    if t > c + 1.5: cartello(d, 160, 164, '1 SU 100', GIALLO, NERO, 8, GIALLO)
[ev('d11', .2 + i * .12, 'click') for i in range(20)]; ev('d11', fr('d11')[0][2][0], 'premio')
def d12(im, d, t, T, F):
    a, b, c = F[0][0], F[1][0], F[2][0]; piatto(d, (36, 48, 92), (42, 56, 104), t)
    for k, (n, y, s, q) in enumerate(((18, 62, 'ITALIA', b + 2.2), (10, 114, 'LOMBARDIA', c))):
        d.rectangle((8, y, 312, y + 46), fill=(50, 66, 118), outline=GRIG2); text(d, s, 14, y + 5, GIALLO if k else BIANCO)
        for i in range(18): x = 20 + i * 15; on = i < n and t > q + i * .05; on and dottore(im, x, y + 42, 0, 2, False, ((70, 50, 44), (30, 24, 34), (200, 150, 80))[i % 3])
        d = ImageDraw.Draw(im); t > q + .9 and cartello(d, 292, y + 20, str(n), GIALLO, NERO, 16)
    text(d, 'ogni 100.000 abitanti', 160, 167, GRIGIO, 8, 'c')
_f = fr('d12')[0]; [ev('d12', _f[1][0] + 2.2 + i * .05, 'blip2', i) for i in range(18)]; [ev('d12', _f[2][0] + i * .05, 'blip2', i) for i in range(10)]; ev('d12', _f[2][0] + .9, 'spento')
def d13(im, d, t, T, F):
    b = F[1][0]; im.paste(CN(H), (0, 0)); stelline(d, t, 50, 90); d.polygon([(0, 110), (60, 84), (260, 84), (320, 110), (320, 130), (0, 130)], fill=(40, 52, 76)); d.rectangle((70, 78, 250, 90), fill=(90, 84, 104)); [d.rectangle((72 + i * 10, 74, 77 + i * 10, 78), fill=(90, 84, 104)) for i in range(18)]; [d.rectangle((96 + i * 34, 52 + i * 7 % 12, 106 + i * 34, 78), fill=(76, 70, 94)) for i in range(4)]; d.ellipse((152, 58, 178, 84), fill=(70, 110, 116)); d.rectangle((0, 124, W, H), fill=(34, 32, 60)); r = random.Random(2)
    for i in range(44):
        x, y = 6 + i % 15 * 21, 128 + i // 15 * 16; on = r.random() < (.35 if t < b else .9); d.rectangle((x, y, x + 15, y + 12), fill=(50, 48, 84)); d.rectangle((x + 4, y + 3, x + 11, y + 9), fill=LUCE if on else (30, 30, 56)); on and t > b and (int(t * 6) + i) % 4 == 0 and d.ellipse((x + 10, y - 3, x + 17, y + 4), fill=ROS, outline=BIANCO)
    d.ellipse((128, 108, 192, 168), fill=(70, 66, 110)); dottore(im, 160, 164, 2 if t > b and int(t * 4) % 2 else 0, 4); d = ImageDraw.Draw(im); t > 2.5 and cartello(d, 226, 100, '1 MEDICO', GIALLO, NERO)
ev('d13', .1, 'vento'); ev('d13', 2.5, 'boom'); [ev('d13', fr('d13')[0][1][0] + i * .45, 'squillo') for i in range(6)]
def d14(im, d, t, T, F):
    b = F[1][0]; piatto(d, (120, 46, 80), (134, 54, 90), t, 1)
    if t < b: telefono(d, 62 + (round(3 * math.sin(t * 50)) if t % .6 < .4 else 0), 112, '116|117'); squilli(d, 62, 112, t, BIANCO); n = conta(t, 1.6, 2.6, 1690000); cartello(d, 206, 88, mille(n), GIALLO, NERO, 16, GIALLO); text(d, 'chiamate nel 2026', 206, 114, BIANCO, 8, 'c')
    else:
        for i in range(3): x = 70 + i * 90; no = i == 2 and t > b + .7; telefono(d, x, 108, 'X' if no else 'OK', (50, 46, 60) if no else (44, 120, 90)); no or squilli(d, x, 108, t, BIANCO, 1); no and (d.line((x - 24, 78, x + 24, 140), fill=ROS, width=5), d.line((x + 24, 78, x - 24, 140), fill=ROS, width=5))
[ev('d14', .1 + i * .6, 'squillo') for i in range(3)]; [ev('d14', 1.8 + i * .11, 'click') for i in range(22)]; ev('d14', fr('d14')[0][1][0] + .7, 'gameover')
def d15(im, d, t, T, F):
    b = F[1][0]; camera(im, d, t); pers(im, 90, 164, k=5, posa=2 if int(t * 2) % 2 and t < b else 0, **MAL); d = ImageDraw.Draw(im); telefono(d, 176, 116, '...' if t < b else '112', (44, 70, 120) if t < b else ROS); t < b and [text(d, '?', 60 + i * 30, 66 + round(4 * math.sin(t * 4 + i * 2)), GIALLO, 16, 'c', NERO) for i in range(3)]; t > b and squilli(d, 176, 116, t, BIANCO)
ev('d15', .3, 'squillo'); ev('d15', 1.3, 'squillo'); [ev('d15', fr('d15')[0][1][0] + i * .18, 'tasto', p) for i, p in enumerate((0, 0, 2))]
def d16(im, d, t, T, F): citta(im, d, t, 'notte', 120); x = -40 + 110 * t; met(im, x, 168 + int(t * 12) % 2, amb(t, True, umore=1), k=1.3); simbolo(ImageDraw.Draw(im), x + 4, 84, 'febbre')
ev('d16', .05, 'nino'); ev('d16', 1.5, 'nino')

def siringa(d, x, y, f=1): d.rectangle((x - 14, y - 4, x + 10, y + 4), fill=(226, 240, 246), outline=NERO); d.rectangle((x - 12, y - 2, x + 2, y + 2), fill=(120, 200, 190)); d.line((x + 10 * f, y, x + 22 * f, y), fill=GRIG2, width=1); d.line((x - 14 * f, y, x - 22 * f, y), fill=NERO, width=2); d.line((x - 22 * f, y - 5, x - 22 * f, y + 5), fill=NERO, width=2)
def d10a(im, d, t, T, F):
    b = F[1][0]; camera(im, d, t); letto(im, 92, 160, t, 2, h=(120, 70, 40)); d = ImageDraw.Draw(im)
    for i in range(3):
        if (int(t * 6) + i) % 3: x = 150 + i * 20; d.polygon([(x, 100), (x + 10, 104), (x + 4, 110), (x + 14, 118), (x - 2, 112), (x + 3, 106)], fill=ROS, outline=NERO)
    n = min(6, 1 + int(max(0, t - 1.6) / .45)); d.rectangle((24, 58, 76, 106), fill=BIANCO, outline=NERO); d.rectangle((24, 58, 76, 70), fill=ROS, outline=NERO); text(d, 'GIORNO', 51, 61, BIANCO, 8, 'c'); text(d, str(n), 51, 80, NERO, 16, 'c')
    if t > b + 1.9: d.rounded_rectangle((120, 54, 212, 78), 6, fill=BIANCO, outline=NERO); d.polygon([(126, 78), (138, 78), (120, 92)], fill=BIANCO); text(d, 'NON RIESCO', 166, 63, NERO, 8, 'c')
[ev('d10a', 1.6 + i * .45, 'click') for i in range(6)]; ev('d10a', fr('d10a')[0][1][0], 'errore')
def d10b(im, d, t, T, F):
    b = F[1][0] - .1
    if t < b: camera(im, d, t); letto(im, 60, 160, t, 2, h=(120, 70, 40)); u = ease((t - .2) / 1.4); dottore(im, 330 - 106 * u, 164, int(t * 7) % 2 if u < 1 else 0, 5, True); d = ImageDraw.Draw(im); t > 2.3 and siringa(d, 186, 104 + round(2 * math.sin(t * 4)), -1)
    else: citta(im, d, t, 'notte', 130); x = -30 + 84 * (t - b); met(im, x, 168 + int(t * 12) % 2, amb(t, True, umore=1), k=1.3); d = ImageDraw.Draw(im); simbolo(d, x, 84, 'schiena'); icona(d, 300, 124, 'H')
[ev('d10b', .2 + i * .22, 'passo', i) for i in range(6)]; ev('d10b', 2.3, 'sale', 6); ev('d10b', fr('d10b')[0][1][0], 'nino'); ev('d10b', fr('d10b')[0][1][0] + 1.45, 'nino')
def d10c(im, d, t, T, F):
    b, c = F[1][0] - .1, F[2][0] - .1
    if t < b: camera(im, d, t); w = round(2 * math.sin(t * 9)); pers(im, 130, 162 + abs(w), k=5, p=(190, 210, 140), **{k: v for k, v in MAL.items()}); d = ImageDraw.Draw(im); d.polygon([(150, 138), (186, 138), (180, 162), (156, 162)], fill=(90, 130, 200), outline=NERO); d.ellipse((150, 133, 186, 143), fill=(60, 90, 150), outline=NERO); [d.ellipse((60 + i * 22, 74 + round(4 * math.sin(t * 5 + i)), 70 + i * 22, 84 + round(4 * math.sin(t * 5 + i))), outline=(170, 210, 110), width=2) for i in range(4)]; orologio(d, 40, 110, 18, 120 + t * 60)
    elif t < c: camera(im, d, t); letto(im, 60, 160, t, 2, h=(120, 70, 40)); dottore(im, 232, 164, 0, 5, True); d = ImageDraw.Draw(im); u = t - b; siringa(d, 196, 108, -1) if u < 2 else [text(d, 'z', 96 + int(v * 26) + i * 3, int(106 - v * 44), BIANCO, 8) for i in range(3) for v in [(t * .5 + i * .33) % 1]]
    else:
        piatto(d, (40, 52, 92), (46, 60, 104), t); dottore(im, 160, 166, 0, 5); d = ImageDraw.Draw(im); k = int(t * 2) % 2; d.rectangle((32, 96, 82, 140), fill=(250, 226, 170), outline=NERO); d.polygon([(24, 96), (90, 96), (57, 70)], fill=(200, 92, 66), outline=NERO); d.rectangle((50, 116, 64, 140), fill=LEG['d'], outline=NERO); ospedale(d, 210, 140, 104, 66); freccia(d, 116, 122, 'sx', GIALLO if not k else GRIG2, 8); freccia(d, 194, 122, 'dx', GIALLO if k else GRIG2, 8); text(d, '?', 161, 76, GIALLO, 16, 'c', NERO)
ev('d10c', .2, 'bolla' if False else 'gorgo2'); ev('d10c', 1.3, 'gorgo2'); ev('d10c', fr('d10c')[0][1][0] + 1.9, 'premio'); [ev('d10c', fr('d10c')[0][2][0] + i * .5, 'blip2', i) for i in range(5)]
def d10d(im, d, t, T, F):
    b = F[1][0] - .1
    if t < b: piatto(d, (36, 40, 80), (42, 46, 92), t); x = 90 + (round(3 * math.sin(t * 50)) if t % .7 < .45 else 0); telefono(d, x, 112, '116|117'); squilli(d, 90, 112, t, GRIG2); d.rectangle((188, 74, 280, 150), fill=(70, 96, 150), outline=NERO); d.rectangle((210, 90, 258, 150), fill=(255, 232, 170), outline=NERO); d.rectangle((216, 132, 252, 137), fill=LEG['m'], outline=NERO); d.rectangle((226, 122, 242, 132), fill=ROS, outline=NERO); int(t * 6) % 2 and [d.line((234 + a * 10, 116, 234 + a * 14, 110), fill=NERO) for a in (-1, 0, 1)]
    else: piatto(d, (120, 46, 80), (134, 54, 90), t, 1); dottore(im, 84, 166, 0, 6); d = ImageDraw.Draw(im); n = min(3, int((t - b - .9) / .25) + 1) if t > b + .9 else 0; telefono(d, 138, 116, '112'[:n] or '...', ROS if n == 3 else (44, 70, 120)); n == 3 and (squilli(d, 138, 116, t, BIANCO, 2), met(im, 236 + 14 * math.sin(t * 2), 158, amb(t, True, '4', True, umore=1), k=1.1))
[ev('d10d', .1 + i * .75, 'squillo') for i in range(3)]; [ev('d10d', fr('d10d')[0][1][0] + .8 + i * .25, 'tasto', p) for i, p in enumerate((0, 0, 2))]; ev('d10d', fr('d10d')[0][1][0] + 1.5, 'nino')
