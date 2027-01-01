from comune import *
# ---------------------------------------------------------------- apertura
def base_(im, d, t, ora='alba'):
    citta(im, d, t, ora, 0); d.rectangle((70, 58, 250, 150), fill=(176, 92, 80), outline=NERO); [d.line((71, y, 249, y), fill=(150, 72, 66)) for y in range(64, 150, 6)]; d.rectangle((62, 52, 258, 60), fill=(90, 60, 70), outline=NERO); d.rectangle((96, 80, 224, 150), fill=(44, 46, 74), outline=NERO); [d.rectangle((96, 80 + i * 4, 224, 82 + i * 4), fill=GRIGIO) for i in range(3)]; d.polygon([(150, 92), (170, 92), (206, 149), (114, 149)], fill=(64, 68, 100)); cartello(d, 160, 66, 'BASE 7', BIANCO, ROS)
def i1(im, d, t, T, F):
    base_(im, d, t); met(im, 160, 152, amb(t, False, umore=2), k=1.25); d = ImageDraw.Draw(im); socc(im, 84, 166, int(t * 4) % 2 * 2); socc(im, 244, 166, 0, flip=True); d = ImageDraw.Draw(im)
    for i in range(16): u = (t * .6 + i * .0625) % 1; x = 110 + i * 37 % 100; y = 140 - u * 50; r = 1 + i % 3; d.ellipse((x - r, y - r, x + r, y + r), outline=BIANCO)
    b = F[1][1] - .9; d.rectangle((268, 92, 310, 142), fill=NERO, outline=BIANCO); d.arc((274, 98, 304, 128), 180, 360, fill=GRIGIO, width=3); a = 3.14 + 3.0 * ease((t - b) / .7); d.line((289, 114, 289 + 13 * math.cos(a), 114 + 13 * math.sin(a)), fill=ROS, width=2); text(d, 'PIENO', 290, 128, VERDE if t > b + .6 else GRIGIO, 8, 'c'); ora_(d, 'ORE 7:00')
ev('i1', 0, 'vento'); ev('i1', fr('i1')[0][1][1] - .3, 'premio')
def i2(im, d, t, T, F):
    piatto(d, (44, 46, 96), (50, 54, 110), t); b = F[1][0]
    for k in range(5):
        if t > .15 + k * .32:
            v = k == 3 and t > b; x = 14 + k * 60; c = (250, 236, 226) if v else (70, 120, 110) if t > b else (74, 80, 140); y = 64 + round(8 * (1 - ease((t - .15 - k * .32) / .2))) - (4 if v and int(t * 6) % 2 else 0); d.rounded_rectangle((x, y, x + 52, y + 84), 5, fill=c, outline=BIANCO); text(d, str(k + 1), x + 27, y + 6, ROS if v else GIALLO, 8, 'c')
            if v: cuore(im, x + 26, y + 46, 3)
            else: icona2(d, x + 26, y + 44, ('sangue', 'febbre', 'schiena', 'foglio', 'foglio')[k], 2)
ev('i2', fr('i2')[0][1][0], 'boom'); [ev('i2', .15 + k * .32, 'pianta', k) for k in range(5)]
def i3(im, d, t, T, F):
    carta(im, t, (1, 0, 1), (1, 0, 1)); d = ImageDraw.Draw(im); x, y = 130, 74; r = (t * 26) % 22; d.ellipse((x - r, y - r, x + r, y + r), outline=GIALLO); d.polygon([(x - 9, y + 5), (x + 9, y + 5), (x, y - 12)], fill=GIALLO, outline=NERO); text(d, '!', x + 1, y - 5, NERO, 8, 'c'); orologio(d, 284, 74, 22, t * 40)
[ev('i3', i * .35, 'click') for i in range(11)]
def i4(im, d, t, T, F):
    citta(im, d, t, 'alba', 90); met(im, 160 + 8 * math.sin(t * 2), 166 + int(t * 12) % 2, amb(t, True, umore=2), k=1); s = 0 if t > .4 else round(40 * (1 - ease(t / .4)))
    if t > F[1][0] - .2: grande(im, "COSA C'È DENTRO", 160, 52, 2, BIANCO, 2, 'c'); grande(im, 'LA SANITÀ', 160, 74, 3, GIALLO, 2, 'c')
ev('i4', .1, 'zip'); ev('i4', fr('i4')[0][1][0] - .2, 'boom'); ev('i4', fr('i4')[0][1][1], 'premio')
def i5(im, d, t, T, F):
    d.rectangle((0, 0, 160, H), fill=(120, 80, 150)); d.rectangle((160, 0, W, H), fill=(40, 120, 110)); d.line((160, 0, 160, H), fill=NERO, width=3); met(im, 80, 128, amb(t, False), k=1.1); d = ImageDraw.Draw(im); timbro(im, 80, 146, 'FINTA', (120, 60, 150), 6, 8); [d.rectangle((196 + i * 22, 130 - h, 212 + i * 22, 130), fill=GIALLO, outline=NERO) for i, h in enumerate((22, 38, 54, 70)) if t > .9 + i * .1]; t > 1.5 and timbro(im, 240, 146, 'VERI', (30, 120, 70), -6, 8)
ev('i5', .9, 'toc'); ev('i5', 1.5, 'premio')
# ---------------------------------------------------------------- A: come funziona
def a1(im, d, t, T, F):
    citta(im, d, t, 'giorno', 0); met(im, 104, 158, amb(t, t < 2, umore=2), k=1.6); b = F[1][0]; grande(im, '7', 64, 60, 3, GIALLO, 2, 'c') if t < b else None
    for i, x in enumerate((196, 222, 248)):
        if t > b + i * .2: socc(im, x, 162 - round(8 * (1 - ease((t - b - i * .2) / .2))), 2 if int(t * 3 + i) % 3 == 0 else 0, 3, False, ((70, 46, 40), (30, 24, 34), (200, 150, 80))[i], PEL4[i])
    if t > b + 1.5: d = ImageDraw.Draw(im); pers(im, 294, 162, **dict(c=(120, 130, 150), j=(120, 130, 150), h=(120, 130, 150)), p=(150, 160, 180), k=3); d = ImageDraw.Draw(im); d.line((280, 128, 308, 162), fill=ROS, width=4); d.line((308, 128, 280, 162), fill=ROS, width=4)
ev('a1', .2, 'moneta', 3); [ev('a1', fr('a1')[0][1][0] + i * .2, 'pianta', i) for i in range(3)]; ev('a1', fr('a1')[0][1][0] + 1.5, 'errore')
def _eli(d, x, y, t): d.ellipse((x - 10, y - 5, x + 8, y + 6), fill=ROS, outline=NERO); d.rectangle((x - 2, y - 4, x + 6, y), fill=CIANO); d.line((x - 10, y, x - 24, y - 3), fill=ROS, width=3); d.line((x - 24, y - 7, x - 24, y + 1), fill=NERO); w = 16 * abs(math.cos(t * 20)) + 3; d.line((x - w, y - 8, x + w, y - 8), fill=NERO); d.line((x - 8, y + 9, x + 7, y + 9), fill=NERO)
def a2(im, d, t, T, F):
    piatto(d, (40, 60, 110), (46, 68, 122), t); n = conta(t, .3, 2.6, 329); b = F[1][0]
    for i in range(n): x, y = 8 + i % 42 * 5, 58 + i // 42 * 9; d.rectangle((x, y, x + 3, y + 4), fill=BIANCO); d.line((x, y + 2, x + 3, y + 2), fill=ARA); d.point((x + 3, y), fill=AZZ)
    cartello(d, 110, 136, f'{n}', GIALLO, NERO, 16, GIALLO)
    m = conta(t, b + .2, 1.6, 100)
    for i in range(m): x, y = 226 + i % 14 * 6, 58 + i // 14 * 7; d.rectangle((x, y + 1, x + 4, y + 3), fill=ROS if i < 46 else (240, 190, 60)); d.rectangle((x + 1, y, x + 3, y), fill=CIANO)
    if m: cartello(d, 268, 116, f'{m}', GIALLO, NERO)
    for i in range(5):
        if t > F[1][1] - 1.1 + i * .15: _eli(d, 196 + i * 28, 150 + round(2 * math.sin(t * 4 + i)), t + i)
[ev('a2', .3 + i * .1, 'blip2', i) for i in range(26)]; ev('a2', 2.9, 'premio'); [ev('a2', fr('a2')[0][1][1] - 1.1 + i * .15, 'sale', i * 3) for i in range(5)]
def a3(im, d, t, T, F):
    d.rectangle((0, 0, W, H), fill=(106, 166, 110)); [d.line((0, y, W, y), fill=(98, 156, 104)) for y in range(0, H, 6)]; b = F[1][0]; n = 300 if t < b else 30; k = conta(t, .2, 1.4, 300)
    if t < b:
        for i in range(k): tizio(im, 6 + i % 30 * 10.6, 64 + i // 30 * 12 + round(math.sin(t * 8 + i)), i)
    else:
        met(im, 58, 150, amb(t, False), k=1.1)
        for i in range(30):
            if t > b + .2 + i * .03: pers(im, 124 + i % 10 * 20, 88 + i // 10 * 32, VEST[i % 6][0], VEST[i % 6][1], VEST[i % 6][2], k=2, p=PEL4[i % 4])
        d = ImageDraw.Draw(im); text(d, '1 omino = 1.000 persone', 216, 164, BIANCO, 8, 'c', NERO)
[ev('a3', .2 + i * .1, 'passo', i) for i in range(14)]; ev('a3', fr('a3')[0][1][0], 'boom'); [ev('a3', fr('a3')[0][1][0] + .2 + i * .1, 'blip2', i) for i in range(9)]
def a4(im, d, t, T, F): carta(im, t, cres=[max(.02, ease((t - .2 - i * .6) / .4)) for i in range(3)], sede=[t > .1 + i * .6 for i in range(3)])
[ev('a4', .2 + i * .6, 'sale', i * 4) for i in range(3)]; ev('a4', fr('a4')[0][1][0], 'premio')
def operatore(im, d, t, parla=True, x=92, c=(60, 110, 120)):
    piatto(d, (30, 42, 72), (34, 48, 82), 0); d.rectangle((150, 56, 310, 124), fill=NERO, outline=GRIG2); pers(im, x, 158, c, (50, 50, 80), (90, 54, 40), k=5); d = ImageDraw.Draw(im); d.arc((x - 15, 101, x + 13, 126), 180, 360, fill=NERO, width=3); d.rectangle((x - 17, 112, x - 12, 121), fill=NERO); d.line((x - 14, 121, x + 2, 126), fill=NERO, width=2); d.rectangle((40, 148, 300, 156), fill=(150, 110, 80), outline=NERO); d.rectangle((44, 156, 296, H), fill=(110, 78, 62))
    if parla and int(t * 7) % 2: d.rectangle((x + 4, 121, x + 8, 124), fill=(120, 40, 50))
def a5(im, d, t, T, F):
    b = F[1][0]
    if t < b: piatto(d, (190, 70, 80), (206, 86, 92), t, 1); x = 160 + (round(3 * math.sin(t * 50)) if t % .5 < .35 else 0); telefono(d, x, 108, '112', (44, 70, 120)); squilli(d, 160, 108, t, BIANCO)
    else: operatore(im, d, t); d = ImageDraw.Draw(im); n = min(9, int((t - b) / .28) + 1); orologio(d, 190, 90, 26, n * 5); cartello(d, 262, 82, f'{n} s', GIALLO, NERO, 16)
ev('a5', .1, 'squillo'); ev('a5', .7, 'squillo'); ev('a5', 1.2, 'squillo'); [ev('a5', fr('a5')[0][1][0] + i * .28, 'click') for i in range(9)]
def _pol(d, x, y): d.polygon([(x - 26, y - 4), (x - 26, y - 14), (x - 14, y - 16), (x - 6, y - 26), (x + 12, y - 26), (x + 20, y - 15), (x + 28, y - 12), (x + 28, y - 4)], fill=(50, 90, 180), outline=NERO); d.polygon([(x - 9, y - 16), (x - 4, y - 23), (x + 10, y - 23), (x + 16, y - 16)], fill=CIANO); d.rectangle((x - 25, y - 12, x + 27, y - 9), fill=BIANCO); [d.ellipse((x + a - 6, y - 10, x + a + 6, y + 2), fill=NERO) for a in (-15, 17)]; d.rectangle((x - 1, y - 30, x + 6, y - 27), fill=AZZ)
def _pomp(d, x, y): d.rectangle((x - 32, y - 26, x + 14, y - 4), fill=ROS, outline=NERO); d.rectangle((x + 14, y - 22, x + 32, y - 4), fill=ROS, outline=NERO); d.rectangle((x + 18, y - 19, x + 29, y - 12), fill=CIANO, outline=NERO); d.line((x - 30, y - 30, x + 20, y - 30), fill=GRIGIO, width=3); [d.line((x - 28 + i * 7, y - 32, x - 28 + i * 7, y - 28), fill=NERO) for i in range(7)]; d.rectangle((x - 31, y - 14, x + 13, y - 11), fill=BIANCO); [d.ellipse((x + a - 6, y - 10, x + a + 6, y + 2), fill=NERO) for a in (-20, 0, 22)]; d.rectangle((x + 20, y - 26, x + 27, y - 23), fill=AZZ)
def a6(im, d, t, T, F):
    b = F[1][0]
    if t < b:
        operatore(im, d, t); d = ImageDraw.Draw(im); im.paste(MAP.crop((40, 60, 196, 124)), (153, 59)); d = ImageDraw.Draw(im); y = 92 - abs(round(5 * math.sin(t * 6))); d.polygon([(226, y - 2), (238, y - 2), (232, y + 8)], fill=ROS); d.ellipse((225, y - 14, 239, y), fill=ROS, outline=NERO); text(d, 'DOVE?', 232, 112, GIALLO, 8, 'c', NERO); return
    piatto(d, (40, 50, 90), (46, 58, 102), t); cx, cy = 50, 110; w = [b + 1.5, b + 2.7, b + 3.7]
    for k, y in enumerate((76, 116, 156)):
        on = t > w[k]; d.line([(cx, cy), (120, y - 10), (190, y - 10)], fill=GIALLO if on else GRIG2, width=4)
        if on: u = (t * 1.5) % 1; x_ = via([(cx, cy), (120, y - 10), (190, y - 10)], u); d.ellipse((x_[0] - 4, x_[1] - 4, x_[0] + 4, x_[1] + 4), fill=BIANCO)
    _pol(d, 246, 78); _pomp(d, 246, 120); met(im, 250, 168, amb(t, True), k=.9); d = ImageDraw.Draw(im); d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=ROS, outline=BIANCO, width=2); text(d, '112', cx + 1, cy - 8, BIANCO, 16, 'c')
_b = fr('a6')[0][1][0]; [ev('a6', _b + q, 'moneta', i * 2) for i, q in enumerate((1.5, 2.7, 3.7))]; ev('a6', .2, 'blip2'); ev('a6', .6, 'blip2')
def a7(im, d, t, T, F):
    piatto(d, (52, 40, 84), (60, 48, 96), t, 2); d.polygon([(70, 92), (250, 92), (200, 122), (120, 122)], fill=GRIG2, outline=NERO); [d.line((80 + i * 12, 94, 124 + i * 5.4, 121), fill=NERO) for i in range(15)]; d.rectangle((66, 86, 254, 92), fill=GRIGIO, outline=NERO); r = random.Random(4)
    for i in range(40):
        u = (t * .8 + i * .0718) % 1.4; no = i % 9 < 4; x = 90 + i * 53 % 140
        if no: y = min(82 - (i % 3) * 7, 40 + u * 110)
        else: y = 40 + u * 110; x = x + (160 - x) * max(0, min(1, (y - 90) / 32)) * .7 if y > 90 else x
        if y < 176: d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(150, 150, 170) if no else ROS, outline=NERO); no or d.rectangle((x - 1, y - 2, x + 1, y + 1), fill=BIANCO)
    cartello(d, 284, 74, '44%', GIALLO, NERO, 16) if t > 1.5 else None
[ev('a7', i * .22, 'goccia', i) for i in range(18)]; ev('a7', fr('a7')[0][1][0], 'errore')
def a8(im, d, t, T, F):
    operatore(im, d, t, True, 92, (190, 90, 60)); d = ImageDraw.Draw(im); b = F[1][0]
    for k, (s, q) in enumerate((('RESPIRA?', 0), ('SVEGLIO?', .9), ('PARLA?', 1.8))):
        if t > b + q: y = 62 + k * 20; d.rounded_rectangle((160, y, 300, y + 16), 4, fill=BIANCO, outline=NERO); text(d, s, 168, y + 5, NERO); d.rectangle((278, y + 3, 288, y + 13), fill=BIANCO, outline=NERO); t > b + q + .5 and (d.line((280, y + 8, 283, y + 11), fill=VER, width=2), d.line((283, y + 11, 290, y + 1), fill=VER, width=2))
[ev('a8', fr('a8')[0][1][0] + q, 'blip2', i) for i, q in enumerate((0, .9, 1.8))]
def a9(im, d, t, T, F):
    a, z = F[1]; piatto(d, (36, 38, 66), (42, 44, 76), t); q = (a, a + .5, a + 2.2, a + 3.9)
    for k, (c, s) in enumerate(((BIANCO, 'BIANCO'), (VERDE, 'VERDE'), (GIALLO, 'GIALLO'), (ROS, 'ROSSO'))):
        x = 46 + k * 76; on = t > q[k]; r = 26 + (round(abs(math.sin(t * 8)) * 3) if on and (k == 3 or t < q[k] + .6) else 0); d.ellipse((x - r, 100 - r, x + r, 100 + r), fill=c if on else tuple(v // 4 for v in c), outline=NERO, width=2); on and d.ellipse((x - 14, 84, x - 6, 92), fill=BIANCO if k else (220, 220, 220)); text(d, s, x, 138, c if on else GRIG2, 8, 'c')
    if t > q[3]: met(im, 40 + (t - q[3]) * 190, 176, amb(t, True), k=.7)
_a = fr('a9')[0][1][0]; [ev('a9', _a + q, 'moneta', i * 3) for i, q in enumerate((0, .5, 2.2))]; ev('a9', _a + 3.9, 'boom'); ev('a9', _a + 3.9, 'nino')
def a10(im, d, t, T, F):
    b = F[1][0]; d.rectangle((0, 0, W, H), fill=(14, 12, 24)); telefono(d, 70, 112, '?', (40, 60, 110)); squilli(d, 70, 112, t, GRIG2)
    d.ellipse((150, 52, 300, 172), fill=(26, 24, 44)); x = 226
    if t < b: d.ellipse((x - 14, 74, x + 14, 102), fill=(50, 48, 76)); d.rounded_rectangle((x - 26, 104, x + 26, 170), 8, fill=(50, 48, 76)); text(d, '?', x + 1, 80 - abs(round(4 * math.sin(t * 5))), GIALLO, 16, 'c')
    else:
        q = ease((t - b) / 1.6); [d.rectangle((168 + i * 30, 150 - 18 - i * 16, 190 + i * 30, 150), fill=(BIANCO, VERDE, GIALLO, ROS)[i] if q * 4 > i else (50, 48, 76), outline=NERO) for i in range(4)]; t > b + 1.7 and freccia(d, 269, 66 + int(t * 8) % 4, 'giu', BIANCO, 6)
ev('a10', .1, 'vento'); [ev('a10', fr('a10')[0][1][0] + i * .4, 'sale', i * 4) for i in range(4)]
def a11(im, d, t, T, F):
    citta(im, d, t, 'giorno', 40); b = F[1][0]
    for i in range(7): met(im, (i * 62 + t * 90) % 430 - 50, 166 + (i % 2) * 10, amb(t + i, i % 2 == 0, str(i + 1)), k=.7)
    d = ImageDraw.Draw(im); n = conta(t, .3, 2.2, 1027756) if t < b else 2808; s = mille(n); cartello(d, 160, 62, s if t < b else '2.800 AL GIORNO', GIALLO, NERO, 16, GIALLO)
[ev('a11', .3 + i * .1, 'click') for i in range(22)]; ev('a11', fr('a11')[0][1][0], 'premio')
def a12(im, d, t, T, F):
    b = F[1][0]
    if t < b:
        stanza(d); u = ease((t - .3) / .6); porta(d, 40, 150, 46, 84, (150, 90, 60), u); g = t > 2.4; socc(im, 110 - 30 * (1 - u), 158, 0, 3); socc(im, 140 - 40 * (1 - u), 158, 0, 3, False, (30, 24, 34), PEL4[1]); d = ImageDraw.Draw(im); d.rounded_rectangle((206, 112, 290, 150), 8, fill=(120, 150, 190), outline=NERO); d.rectangle((200, 126, 212, 152), fill=(96, 124, 164), outline=NERO); d.rectangle((284, 126, 296, 152), fill=(96, 124, 164), outline=NERO); pers(im, 248, 146, (230, 170, 90), (90, 90, 120), (120, 70, 40), 2 if g else 0, True, 3); d = ImageDraw.Draw(im); r = 11; x = 248; c = VERDE if g else GIALLO; d.ellipse((x - r, 84 - r, x + r, 84 + r), fill=c, outline=NERO, width=2)
    else:
        piatto(d, (34, 74, 84), (40, 84, 94), t); n = min(7, int((t - b) / .3))
        for i in range(10): x = 10 + i * 31; on = i < n; c = (BIANCO if i % 3 == 0 else VERDE) if on else (70, 90, 100); d.rounded_rectangle((x, 70, x + 26, 128), 4, fill=c, outline=NERO); pers(im, x + 13, 122, VEST[i % 6][0], VEST[i % 6][1], VEST[i % 6][2], k=2, p=PEL4[i % 4]); d = ImageDraw.Draw(im)
        text(d, 'area di Milano, 2024', 160, 142, BIANCO, 8, 'c', NERO); n == 7 and cartello(d, 160, 156, '69%', GIALLO, NERO, 16)
ev('a12', .3, 'zip'); ev('a12', 2.4, 'premio'); [ev('a12', fr('a12')[0][1][0] + .3 + i * .3, 'sale', i * 2) for i in range(7)]
def a13(im, d, t, T, F):
    b = F[1][0]; stanza(d, (190, 206, 226), (178, 196, 218), (110, 104, 124)); k = -1 if t < b else 1 if t > b + 1.5 else -1
    for i, (s, c) in enumerate((('MEDICO', (70, 130, 190)), ('NOTTE', (90, 80, 160)), ('112', ROS))): x = 52 + i * 84; porta(d, x, 150, 44, 78, c, ease((t - b - 1.2) / .6) if i < 2 and t > b + 1.2 else 0); cartello(d, x + 22, 56, s, BIANCO, NERO)
    pers(im, 284 - (70 * ease((t - b - 1.6) / 1.2) if t > b + 1.6 else 0), 164, (230, 170, 90), (90, 90, 120), (120, 70, 40), int(t * 6) % 2 if t > b + 1.6 else 0, True, 3)
ev('a13', fr('a13')[0][1][0] + 1.2, 'zip'); ev('a13', fr('a13')[0][1][0] + 1.6, 'premio')
