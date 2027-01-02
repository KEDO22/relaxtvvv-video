from comune import *
# ---------------------------------------------------------------- B: la casa di riposo
def b1(im, d, t, T, F):
    u = ease(t / 2.6); citta(im, d, t * (1 - u * .9), 'giorno', 60 * (1 - u)); palazzina(d, 190, 150, 110, 76, s='CASA RIPOSO'); met(im, -50 + 150 * u, 168, amb(t, True), k=1); d = ImageDraw.Draw(im); pers(im, 282, 166, posa=2 if t > 2.4 else 0, flip=True, k=2, **INF); d = ImageDraw.Draw(im); ora_(d, 'ORE 9:00')
ev('b1', .1, 'nino'); ev('b1', 2.7, 'toc')
def b2(im, d, t, T, F):
    stanza(d, (210, 228, 214), (200, 220, 206), (160, 120, 92)); d.rectangle((210, 62, 262, 106), fill=(130, 204, 244), outline=NERO); d.line((236, 62, 236, 106), fill=BIANCO); d.ellipse((244, 66, 256, 78), fill=GIALLO); letto(im, 60, 160, t, 2); d = ImageDraw.Draw(im); b = F[1][0]
    d.rectangle((208, 140, 256, 145), fill=LEG['m'], outline=NERO); d.rectangle((228, 145, 234, 160), fill=LEG['d']); d.rectangle((222, 126, 240, 140), fill=BIANCO, outline=NERO); d.arc((236, 128, 247, 138), 270, 90, fill=NERO, width=2); [d.line((226 + i * 5, 122 - (t * 12 + i * 5) % 14, 228 + i * 5, 119 - (t * 12 + i * 5) % 14), fill=BIANCO) for i in range(3)]
    if t < b: q = round(abs(math.sin(t * 4)) * 4); simbolo(d, 86, 78 - q, 'sangue'); cartello(d, 140, 78, 'ALDO, 86', BIANCO, NERO)
    elif t > b + 1: d.rounded_rectangle((100, 66, 194, 96), 6, fill=BIANCO, outline=NERO); d.polygon([(108, 96), (118, 96), (98, 110)], fill=BIANCO); text(d, 'È LUNGO!' if int((t - b) / 1.2) % 2 else 'IL CAFFÈ', 148, 77, NERO, 8, 'c')
ev('b2', .4, 'goccia'); [ev('b2', fr('b2')[0][1][0] + 1 + i * .12, 'blip2', i) for i in range(6)]
def rsa_(im, d, t, on=(1, 1, 1)):
    d.rectangle((0, 0, W, H), fill=(104, 184, 244)); nuvole(d, t); d.rectangle((0, 168, W, H), fill=ERBA); d.polygon([(20, 62), (300, 62), (280, 52), (40, 52)], fill=(150, 90, 170), outline=NERO); d.rectangle((26, 62, 294, 168), fill=(226, 210, 196), outline=NERO)
    for k, (x0, x1, c) in enumerate(((30, 114, (206, 232, 226)), (118, 202, (240, 220, 230)), (206, 290, (222, 226, 246)))):
        d.rectangle((x0, 66, x1, 164), fill=c if on[k] else tuple(v // 3 for v in c), outline=NERO); d.rectangle((x0 + 1, 158, x1 - 1, 163), fill=(150, 110, 84))
def b3(im, d, t, T, F):
    s = ease((t - .1) / .9); q = [F[1][0], F[1][0] + 1.3, F[2][0]]; rsa_(im, d, t, [t > v for v in q]); d.rectangle((38, 92, 58, 112), fill=BIANCO, outline=NERO); d.rectangle((46, 95, 50, 109), fill=ROS); d.rectangle((41, 100, 55, 104), fill=ROS); pers(im, 84, 158, posa=int(t * 5) % 2, k=4, **INF); d = ImageDraw.Draw(im); d.rectangle((126, 128, 148, 154), fill=GRIGIO, outline=NERO); [d.rectangle((127, y, 147, y + 3), fill=BIANCO) for y in (131, 139, 147)]; pers(im, 172, 158, posa=int(t * 5) % 2, k=4, **OSS); d = ImageDraw.Draw(im); d.rectangle((262, 132, 288, 137), fill=LEG['m'], outline=NERO); d.rectangle((270, 120, 282, 132), fill=NERO); d.rectangle((272, 122, 280, 130), fill=CIANO); dottore(im, 236, 158, k=4); d = ImageDraw.Draw(im)
    for k, (x, n) in enumerate(((72, 'INFERMIERI'), (160, 'OPERATORI'), (248, 'MEDICO'))): t > q[k] and cartello(d, x, 73, n, NERO, GIALLO)
    if t < q[0]: x = 26 + 268 * s; d.rectangle((x, 52, 300, 168), fill=(250, 222, 160)); d.line((x, 48, x, 172), fill=ROS, width=3); scintille(d, x, 60 + (t * 300) % 100, .05, 8)
ev('b3', .1, 'sega'); ev('b3', .5, 'sega'); _q = fr('b3')[0]; [ev('b3', v, 'moneta', i * 3) for i, v in enumerate((_q[1][0], _q[1][0] + 1.3, _q[2][0]))]
def agenda(d, x, y, w=72, h=70, tit='AGENDA', scelto=(2, 2), u=1):
    d.rectangle((x, y, x + w, y + h), fill=BIANCO, outline=NERO); d.rectangle((x, y, x + w, y + 14), fill=ROS, outline=NERO); text(d, tit, x + w // 2 + 1, y + 4, BIANCO, 8, 'c'); [d.rectangle((x + 6 + c * 13, y + 20 + r * 12, x + 15 + c * 13, y + 28 + r * 12), fill=VER if (c, r) == scelto and u else (226, 222, 214), outline=(160, 156, 160)) for r in range(4) for c in range(5) if x + 15 + c * 13 < x + w]
def b4(im, d, t, T, F):
    a, b = F[1]; piatto(d, (60, 120, 130), (68, 132, 142), t, 1); q = [a - .1, a + 1.1, a + 2.3]
    for k in range(3):
        x = 12 + k * 102
        if t > q[k]:
            d.rounded_rectangle((x, 60, x + 92, 156), 6, fill=(246, 236, 214), outline=NERO); text(d, str(k + 1), x + 8, 66, ROS)
            if k == 0: telefono(d, x + 48, 108, 'OSPE|DALE'); squilli(d, x + 48, 108, t, VER, 2)
            elif k == 1: agenda(d, x + 12, 76, 70, 70, 'GIORNO', (2, 2), int(t * 5) % 3)
            else: met(im, x + 46, 136, furgone(t), k=1); d = ImageDraw.Draw(im); [d.rectangle((x + 4 + (i * 20 - t * 60) % 84, 142, x + 12 + (i * 20 - t * 60) % 84, 144), fill=GRIG2) for i in range(4)]
        if k and t > q[k]: freccia(d, x - 7, 108, 'dx', GIALLO, 6)
    if t < a - .1: letto(im, 120, 160, t, 1); timbro(im, 160, 92, 'SI PUÒ', (30, 120, 70), 6)
[ev('b4', fr('b4')[0][1][0] - .1 + k * 1.2, 'pianta', k * 2) for k in range(3)]; ev('b4', .5, 'toc')
def b5(im, d, t, T, F):
    u = ease((t - .3) / 4.6); carta(im, t); alto(im, *via(STRA[1], u), t, 'P', True); d = ImageDraw.Draw(im); [d.rectangle((p[0] - 1, p[1] - 1, p[0] + 1, p[1] + 1), fill=VERD2) for p in (via(STRA[1], i / 20) for i in range(1, 20)) if int(p[0]) % 2 or True]; alto(im, *via(STRA[1], u), t, 'P', True); d = ImageDraw.Draw(im); cartello(d, 154, 160, 'ORE 10:00', VERDE, NERO, 8, VERDE)
ev('b5', .3, 'premio'); [ev('b5', .6 + i * .3, 'passo', i) for i in range(14)]
def moneta_(d, x, y, r=5): d.ellipse((x - r, y - r, x + r, y + r), fill=GIALLO, outline=(150, 92, 36)); d.line((x - 1, y - r // 2, x - 1, y + r // 2), fill=(255, 244, 190))
def b6(im, d, t, T, F):
    b = F[1][0]; piatto(d, (120, 84, 60), (132, 94, 68), t, 2); x = 160; y = 62 + round(3 * math.sin(t * 3)); d.polygon([(x - 28, y), (x + 28, y), (x + 28, y + 76), *[(x + 28 - i * 7, y + 76 + (5 if i % 2 else 0)) for i in range(1, 8)], (x - 28, y + 76)], fill=BIANCO, outline=NERO); text(d, 'CONTO', x + 1, y + 6, NERO, 8, 'c'); [d.line((x - 20, y + 22 + i * 9, x + 8 - i * 4 % 9, y + 22 + i * 9), fill=GRIG2) for i in range(4)]; text(d, 'EURO ?', x + 1, y + 60, ROS, 8, 'c')
    if t > b - .2: palazzina(d, 22, 158, 64, 44, s=None); s = (t - b) % .5; moneta_(d, 88 + 40 * min(1, s * 2), 120 - 20 * math.sin(s * 6.28)) if t < b + 1.3 else None
    if t > b + 1.1:
        pers(im, 244, 160, (190, 90, 120), (70, 70, 110), (90, 50, 40), k=3, flip=True); pers(im, 272, 160, (90, 140, 110), (60, 60, 90), (40, 30, 40), k=3, flip=True); d = ImageDraw.Draw(im); s = (t - b) % .5; moneta_(d, 230 - 38 * min(1, s * 2), 120 - 20 * math.sin(s * 6.28))
ev('b6', .1, 'pagina'); [ev('b6', fr('b6')[0][1][0] + i * .4, 'moneta', i) for i in range(6)]
def b7(im, d, t, T, F):
    piatto(d, (180, 50, 66), (194, 62, 76), t, 1); telefono(d, 84, 108, '112', (44, 70, 120)); squilli(d, 84, 108, t, BIANCO, 2); u = ease((t - .9) / .25); t > .9 and grande(im, '0 EURO', 214, 84 - round(20 * (1 - u)), 3, GIALLO, 3, 'c')
ev('b7', .1, 'squillo'); ev('b7', 1.1, 'boom'); ev('b7', 1.3, 'premio')
def b8(im, d, t, T, F):
    d.rectangle((0, 0, W, H), fill=(18, 16, 30)); b, c = F[1][0], F[2][0]; N_ = (26, 22, 38); L = ((84, 7, 0), (40, 5, .9), (128, 5, 1.3), (18, 4, 1.7), (152, 4, 2.0), (62, 4, 2.3), (106, 4, 2.6)); d.polygon([(50, 0), (120, 0), (168, 168), (2, 168)], fill=(76, 68, 102)); d.ellipse((2, 156, 168, 174), fill=(92, 84, 120))
    for k, (x, z, q) in sorted(enumerate(L), key=lambda v: v[1][1]):
        if t >= q: v = spr(_s_ombra, dict(h=N_, p=N_, k=N_, c=N_, y=((120, 74, 40), (70, 50, 40))[k % 2], j=N_, n=N_)); v = v.resize((7 * z, 11 * z), 0); paste(im, v, x - v.width // 2, 166 - v.height - (round(abs(math.sin(t * 6 + k)) * 2) if t > b and int(t * 2 + k) % 3 == 0 else 0))
    d = ImageDraw.Draw(im)
    if b < t:
        n = min(18, int((t - b) / .24)) if t < c else 18
        for i in range(n): x, y = 190 + i % 6 * 21, 66 + i // 6 * 26; d.rounded_rectangle((x - 8, y - 8, x + 8, y + 10), 2, fill=(80, 74, 110), outline=NERO); d.polygon([(x - 7, y - 1), (x + 7, y - 1), (x, y - 7)], fill=(190, 130, 210)); d.rectangle((x - 5, y - 1, x + 5, y + 7), fill=(250, 222, 160)); d.ellipse((x + 4, y - 9, x + 10, y - 3), fill=VERDE if i % 3 else BIANCO, outline=NERO)
    if t > c: [moneta_(d, 190 + i * 18, 152 + round(2 * math.sin(t * 5 + i)), 6) for i in range(7)]; d.line((182, 142, 308, 162), fill=ROS, width=4)
def provetta(d, cx, y, h=78, s='K+'): d.rounded_rectangle((cx - 10, y, cx + 10, y + h), 9, fill=(226, 240, 246), outline=NERO); d.rounded_rectangle((cx - 7, y + h // 3, cx + 7, y + h - 3), 6, fill=ROS); d.rectangle((cx - 13, y - 4, cx + 13, y + 4), fill=TEAL, outline=NERO); text(d, s, cx + 1, y + h // 2, BIANCO, 8, 'c')
def saturi(d, cx, y, giu=True, t=0): d.rounded_rectangle((cx - 28, y, cx + 28, y + 44), 5, fill=(50, 60, 90), outline=NERO); d.rectangle((cx - 23, y + 5, cx + 23, y + 26), fill=NERO); text(d, 'O2', cx - 9, y + 12, CIANO, 8, 'c'); freccia(d, cx + 12, y + 12 + int(t * 6) % 3, 'giu' if giu else 'su', ROS if giu else VERDE, 6); d.ellipse((cx - 5, y + 30, cx + 5, y + 40), fill=ROS if giu and int(t * 5) % 2 else VERDE if not giu else (90, 40, 50), outline=NERO)
def b8a(im, d, t, T, F):
    (a, a2), (b, b2) = F; piatto(d, (70, 52, 96), (80, 60, 110), t); q = (a, a2 - .9, b, b2 - 1.3)
    for k in range(4):
        if t > q[k]:
            x = 8 + k * 78; cx = x + 35; tr = round(math.sin(t * 40)) if k == 0 else 0; d.rounded_rectangle((x + tr, 60, x + 70 + tr, 158), 6, fill=((250, 222, 190), (236, 226, 246), (226, 240, 226), (214, 232, 246))[k], outline=NERO)
            if k == 0: icona2(d, cx + tr, 98, 'febbre', 3)
            elif k == 1: icona2(d, cx - 6, 100, 'schiena', 3)
            elif k == 2: provetta(d, cx, 68, 66)
            else: saturi(d, cx, 78, True, t)
            text(d, ('TREMORI', 'SCIATICA', 'POTASSIO', 'OSSIGENO')[k], cx + 1 + tr, 144, NERO, 8, 'c')
_f = fr('b8a')[0]; [ev('b8a', q, 'pianta', i * 2) for i, q in enumerate((_f[0][0], _f[0][1] - .9, _f[1][0], _f[1][1] - 1.3))]
def b8b(im, d, t, T, F):
    b, c = F[1][0] - .1, F[2][0] - .1
    if t < b: piatto(d, (150, 36, 54), (164, 46, 64), t, 1); provetta(d, 74, 66, 84); saturi(d, 160, 84, True, t); cuore(im, 250, 108, 7 if int(t * 5) % 2 else 6); d = ImageDraw.Draw(im); d.polygon([(284, 88), (310, 88), (297, 62)], fill=GIALLO, outline=NERO); text(d, '!', 298, 76, NERO, 8, 'c')
    elif t < c: stanza(d, (226, 236, 226), (214, 228, 216), (150, 116, 92)); letto(im, 96, 160, t, 2); pers(im, 60, 162, k=5, posa=int(t * 3) % 2 * 0, **INF); dottore(im, 262, 162, 0, 5, True); d = ImageDraw.Draw(im); d.rectangle((166, 64, 210, 90), fill=NERO, outline=GRIGIO); d.line([(168 + i, 78 - (10 if (i - int(t * 30)) % 20 in (4, 5) else 0)) for i in range(40)], fill=VERDE)
    else:
        u = ease((t - c - .5) / 1.6); d.rectangle((0, 0, W, H), fill=(206, 226, 230)); [d.line((x, 0, x, H), fill=(188, 210, 216)) for x in range(0, W, 30)]; d.rounded_rectangle((70, 62, 104, 176), 16, fill=(236, 244, 244), outline=NERO); text(d, 'O2', 88, 116, TEAL, 8, 'c'); d.rectangle((104, 84, 130, 92), fill=GRIG2, outline=NERO); d.ellipse((126, 62, 176, 112), fill=BIANCO, outline=NERO, width=2); a = -2.6 + 2.0 * u; d.arc((132, 68, 170, 106), 200, 340, fill=VER, width=3); d.line((151, 87, 151 + 16 * math.cos(a), 87 + 16 * math.sin(a)), fill=ROS, width=2); dottore(im, 226, 166, 0, 6, True); d = ImageDraw.Draw(im); d.line((204, 134, 174, 104), fill=(240, 190, 150), width=6); cartello(d, 284, 74, 'MEDICO', NERO, GIALLO)
_f = fr('b8b')[0]; ev('b8b', .1, 'boom'); ev('b8b', .9, 'errore'); ev('b8b', _f[1][0] - .1, 'blip2'); ev('b8b', _f[2][0] + .4, 'vento'); ev('b8b', _f[2][0] + 2.1, 'premio')
_s_ombra = ["..hhh..", ".hhhhh.", "..ppp..", "..ppp..", ".ccccc.", "cyyyyyc", "c.ccc.c", "..jjj..", "..j.j..", "..j.j..", "..n.n.."]
_f = fr('b8')[0]; ev('b8', .1, 'click'); [ev('b8', _f[1][0] + i * .24, 'squillo' if i % 6 == 0 else 'blip2', i) for i in range(18)]; ev('b8', _f[2][0], 'moneta', 2)
def b9(im, d, t, T, F):
    piatto(d, (70, 84, 110), (78, 94, 122), t); b = F[1][0]; d.rectangle((40, 60, 130, 156), fill=(250, 246, 236), outline=NERO); [d.line((48, 72 + i * 9, 120 - i * 7 % 20, 72 + i * 9), fill=GRIG2) for i in range(5)]; t > .5 and timbro(im, 86, 134, 'RACCONTO', (160, 80, 40), 8, 8); d = ImageDraw.Draw(im); d.rectangle((184, 60, 288, 156), fill=(250, 246, 236), outline=NERO); d.line((196, 70, 196, 146), fill=NERO, width=2); d.line((196, 146, 280, 146), fill=NERO, width=2); [d.rectangle((204 + i * 19, 146 - h, 216 + i * 19, 146), outline=GRIGIO) for i, h in enumerate((30, 46, 24, 56))]
    if t > b: text(d, '?', 242, 92 - abs(round(5 * math.sin(t * 5))), ROS, 16, 'c', BIANCO)
ev('b9', .5, 'toc'); ev('b9', fr('b9')[0][1][0], 'errore')
def _ped(d, x, c): d.rounded_rectangle((x, 58, x + 88, 154), 6, fill=c, outline=NERO)
def b10(im, d, t, T, F):
    a, z = F[1]; b = a
    if t < a - .1:
        d.rectangle((0, 0, W, H), fill=(104, 184, 244)); nuvole(d, t); bordo(d, 156); d.rectangle((0, 160, W, H), fill=ERBA)
        for i in range(4): x = 10 + i * 78; palazzina(d, x, 158, 62, 42, tetto=((150, 90, 170), (70, 140, 150), (200, 110, 80), (90, 120, 190))[i]); ok = i in (1, 3); t > .5 + i * .25 and (d.ellipse((x + 22, 66, x + 42, 86), fill=VER if ok else ROS, outline=NERO), text(d, 'V' if ok else '!', x + 33, 73, BIANCO, 8, 'c'))
        return
    piatto(d, (150, 36, 54), (164, 46, 64), t, 1)
    for k, q in enumerate((a, a + 1.2, a + 2.4)):
        if t > q:
            x = 14 + k * 102; _ped(d, x, (250, 232, 220)); cx = x + 44
            if k == 0: [d.polygon([(x + 8 + i * 14, 148), (x + 8 + i * 14, 96 + i * 13), (x + 22 + i * 14, 96 + i * 13), (x + 22 + i * 14, 148)], fill=GRIGIO, outline=NERO) for i in range(4)]; v = spr(mondo._g, dict(P, **{'c': ALDO['c'], 'j': ALDO['j'], 'h': ALDO['h']})); v = v.resize((21, 33), 0).rotate(-60, expand=True); paste(im, v, cx - 2, 74 + round(abs(math.sin(t * 6)) * 3)); d = ImageDraw.Draw(im)
            elif k == 1: s = 2 * math.sin(t * 14); [d.ellipse((cx + g * 18 - 14 - s, 80, cx + g * 18 + 14 + s, 138), fill=(236, 130, 140), outline=NERO) for g in (-1, 1)]; d.line((cx, 66, cx, 96), fill=(190, 90, 100), width=5); d.line((cx, 94, cx - 14, 106), fill=(190, 90, 100), width=3); d.line((cx, 94, cx + 14, 106), fill=(190, 90, 100), width=3)
            else: d.rounded_rectangle((cx - 10, 68, cx + 10, 146), 9, fill=(226, 240, 246), outline=NERO); d.rounded_rectangle((cx - 7, 98, cx + 7, 143), 6, fill=ROS); d.rectangle((cx - 13, 64, cx + 13, 72), fill=TEAL, outline=NERO); int(t * 6) % 2 and (d.polygon([(cx + 16, 110), (cx + 38, 110), (cx + 27, 88)], fill=GIALLO, outline=NERO), text(d, '!', cx + 28, 100, NERO, 8, 'c'))
_a = fr('b10')[0][1][0]; [ev('b10', .5 + i * .25, 'blip2', i) for i in range(4)]; [ev('b10', _a + i * 1.2, 'boom') for i in range(3)]
def b11(im, d, t, T, F):
    b = F[1][0]
    if t < b: piatto(d, (60, 120, 130), (68, 132, 142), t, 1); agenda(d, 60, 60, 86, 84, 'DOMANI', (3, 1), int(t * 4) % 3); cartello(d, 222, 76, '10:00', VERDE, NERO, 16, VERDE); met(im, 222, 152, furgone(t), k=1)
    else: citta(im, d, t, 'giorno', 110); met(im, 60 + (t - b) * 50, 166 + int(t * 12) % 2, amb(t, True, umore=1), k=1.3); d = ImageDraw.Draw(im); simbolo(d, 76 + (t - b) * 50, 80, 'sangue'); d.line((20, 62, 20, 62), fill=NERO)
ev('b11', .2, 'premio'); ev('b11', fr('b11')[0][1][0], 'nino'); ev('b11', fr('b11')[0][1][0] + 1.5, 'nino')
# ---------------------------------------------------------------- C: il pronto soccorso
def piazzale(im, d, t, n=3, ora='giorno'):
    citta(im, d, t, ora, 0, 128); ospedale(d, 180, 128, 136, 72, ora == 'notte'); d.rectangle((0, 128, W, H), fill=(74, 74, 92)); d.line((0, 128, W, 128), fill=BIANCO); [d.line((x, 130, x - 20, H), fill=(104, 104, 124)) for x in range(20, W + 30, 50)]
def c1(im, d, t, T, F):
    piazzale(im, d, t); u = ease(t / 1.6); met(im, 262, 152, amb(0, False, '4', False)); met(im, 176, 156, amb(0, False, '9', False)); met(im, -50 + 130 * u, 164, amb(t, u < 1, umore=1 if u >= 1 else 0)); d = ImageDraw.Draw(im); t > F[1][0] + 1.5 and cartello(d, 78, 100, 'FERMA', BIANCO, ROS, 16); ora_(d, 'ORE 10:00')
ev('c1', .1, 'nino'); ev('c1', fr('c1')[0][1][0] + 1.5, 'errore')
def c2(im, d, t, T, F):
    b = F[1][0]; stanza(d, (214, 232, 232), (204, 224, 226), (140, 150, 160), 150)
    if t < b:
        u = ease((t - .8) / 1.6); letto(im, 196, 156, t); v = Image.new('RGBA', (66, 34)); d = ImageDraw.Draw(im); d.rectangle((40, 130, 104, 136), fill=TEAL, outline=NERO); d.line((52, 136, 92, 152), fill=GRIG2, width=2); d.line((92, 136, 52, 152), fill=GRIG2, width=2); [d.ellipse((x - 4, 150, x + 4, 158), fill=NERO) for x in (52, 92)]
        x = 72 + 140 * u; y = 128 - 26 * math.sin(u * 3.14); u < 1 and (pers(im, x, y + 6, posa=2, k=2, **ALDO)); socc(im, 24, 162, 0, 3); socc(im, 124, 162, 2 if 0 < u < 1 else 0, 3, True); pers(im, 284, 162, k=3, flip=True, **INF); d = ImageDraw.Draw(im); [freccia(d, 140 + i * 14, 90, 'dx' if t < .8 + 1.6 else 'sx', GIALLO, 6) for i in range(3) if (int(t * 6) - i) % 4]
    else:
        for i in range(4): letto(im, 4 + i * 80, 156, t, 1, h=((226, 226, 230), (90, 54, 40), (200, 150, 80), (40, 30, 40))[i])
        d = ImageDraw.Draw(im); cartello(d, 160, 74, 'TUTTO PIENO', BIANCO, ROS, 16 if int(t * 3) % 4 else 16)
ev('c2', 1.0, 'salto'); ev('c2', 2.4, 'toc'); ev('c2', fr('c2')[0][1][0], 'errore')
def c3(im, d, t, T, F):
    b = F[1][0]; inf = t > b; piatto(d, (40, 44, 84) if inf else (90, 150, 190), (48, 52, 96) if inf else (100, 160, 200), t); m = 28 * min(1, max(0, t - .6) / 2) if not inf else 660 * min(1, (t - b) / 1.8); orologio(d, 76, 108, 46, m); s = f'{int(m)} MINUTI' if not inf else f'{int(m // 60)} ORE'; grande(im, s, 220, 74, 2 if not inf else 3, GIALLO, 2, 'c'); d = ImageDraw.Draw(im)
    if inf: [(d.ellipse((140 + i * 41 % 170 - 5, 130 + i * 17 % 30 - 5, 140 + i * 41 % 170 + 5, 130 + i * 17 % 30 + 5), fill=(150, 210, 90), outline=NERO), [d.point((140 + i * 41 % 170 + 8 * math.cos(a + t * 3), 130 + i * 17 % 30 + 8 * math.sin(a + t * 3)), fill=(150, 210, 90)) for a in range(6)]) for i in range(8)]
    else: met(im, 220, 160, amb(t, False, umore=1))
[ev('c3', .6 + i * .2, 'click') for i in range(10)]; _b = fr('c3')[0][1][0]; [ev('c3', _b + i * .09, 'click') for i in range(20)]; ev('c3', _b + 1.8, 'gameover')
def c4(im, d, t, T, F):
    a, b, c = F[0][0], F[1][0], F[2][0]; piatto(d, (34, 62, 92), (40, 70, 104), t)
    if t < c:
        ospedale(d, 16, 150, 104, 84); d.rectangle((0, 150, W, H), fill=(74, 74, 92))
        for i in range(34): x = 330 - (t * (26 + i % 5 * 4) + i * 41) % 262; tizio(im, x, 158 + i % 4 * 6, i, int(t * 7 + i) % 2, True)
        d = ImageDraw.Draw(im)
        n = conta(t, b - .4, 1.8, 79474); t > b - .4 and cartello(d, 256, 92, mille(n), GIALLO, NERO, 16, GIALLO); text(d, 'persone', 256, 116, BIANCO, 8, 'c') if t > b - .4 else None
    else:
        for i in range(4): x = 40 + i * 48; on = i == 3; pers(im, x, 150, VEST[i][0], VEST[i][1], VEST[i][2], k=5, p=PEL4[i])
        met(im, 262, 156, amb(t, True), k=1); d = ImageDraw.Draw(im); d.rectangle((160, 88, 208, 154), outline=GIALLO, width=2); cartello(d, 262, 84, '1 SU 4', GIALLO, NERO, 16)
_f = fr('c4')[0]; [ev('c4', .2 + i * .2, 'passo', i) for i in range(20)]; [ev('c4', _f[1][0] - .4 + i * .1, 'click') for i in range(18)]; ev('c4', _f[2][0], 'boom')
def c5(im, d, t, T, F):
    b = F[1][0]; d.rectangle((0, 0, W, H), fill=(70, 120, 180)); d.rectangle((0, 158, W, H), fill=(74, 74, 92)); d.rectangle((92, 58, 300, 158), fill=(230, 230, 236), outline=NERO); d.rectangle((92, 52, 300, 58), fill=ROS); d.rectangle((98, 62, 178, 154), fill=(214, 232, 232), outline=NERO); d.rectangle((184, 62, 294, 106), fill=(236, 226, 206), outline=NERO); d.rectangle((184, 110, 294, 154), fill=(236, 226, 206), outline=NERO); text(d, 'P.S.', 138, 66, ROS, 8, 'c'); text(d, 'REPARTO', 239, 66, (60, 90, 160), 8, 'c')
    for i in range(4): letto(im, 186 + i % 2 * 54, 105 + i // 2 * 47, t, 1, h=((226, 226, 230), (90, 54, 40), (200, 150, 80), (40, 30, 40))[i]); 
    for i in range(3): letto(im, 104, 104 + i * 24, t, 1)
    met(im, 44, 170, amb(t, False, umore=1), k=.9); d = ImageDraw.Draw(im)
    if t < b and t > .3: freccia(d, 84, 100, 'dx', GIALLO, 9) if t < 1.9 else None; t > 1.9 and freccia(d, 306, 100, 'sx', ROS, 9)
    elif t > b: x = 181; d.rectangle((x - 3, 90, x + 3, 132), fill=ROS, outline=NERO); d.ellipse((x - 11, 100, x + 11, 122), fill=ROS, outline=BIANCO, width=2); d.rectangle((x - 7, 109, x + 7, 113), fill=BIANCO)
ev('c5', .4, 'blip2'); ev('c5', 1.9, 'boom'); ev('c5', fr('c5')[0][1][0], 'errore')
def c6(im, d, t, T, F):
    b = F[1][0]; stanza(d, (190, 220, 214), (180, 212, 206), (120, 130, 130), 176); u = .25 + .75 * ease((t - .6) / 4.2); d.rectangle((146, 44, 156, 62), fill=GRIGIO, outline=NERO); d.rectangle((146, 52, 176, 60), fill=GRIGIO, outline=NERO); d.rectangle((168, 58, 176, 66), fill=GRIGIO, outline=NERO); y = 150 - int(66 * u)
    d.polygon([(40, 80), (280, 80), (250, 156), (70, 156)], fill=(244, 246, 248), outline=NERO); d.polygon([(50, 86), (270, 86), (244, 150), (76, 150)], fill=(206, 216, 222)); w = lambda yy: 26 * (150 - yy) / 64; d.polygon([(76 - w(y), y), (244 + w(y), y), (244, 150), (76, 150)], fill=(70, 150, 216)); [d.line((90 + i * 30 + 6 * math.sin(t * 3 + i), y + 3, 104 + i * 30 + 6 * math.sin(t * 3 + i), y + 3), fill=CIANO) for i in range(5)]; d.rectangle((169, 66, 175, y), fill=(130, 200, 240)); d.ellipse((150, 142, 172, 152), fill=(90, 60, 50), outline=NERO); d.rectangle((154, 156, 166, 176), fill=GRIGIO, outline=NERO)
    for i in range(3):
        if t > .8 + i * .5: met(im, 92 + i * 62, y + 7 + round(2 * math.sin(t * 3 + i)), amb(t, False, ('7', '4', '9')[i], True, umore=1), k=.62)
    if u > .97: d = ImageDraw.Draw(im); [goccia(d, 46 + i * 228, 92 + (t * 50 + i * 20) % 70, 1, (70, 150, 216)) for i in (0, 1)]
ev('c6', .3, 'gorgo2'); ev('c6', 1.3, 'gorgo2'); ev('c6', 2.6, 'gorgo2'); [ev('c6', 5 + i * .35, 'goccia', i) for i in range(5)]

def c7(im, d, t, T, F):
    b = F[1][0]; u = t; citta(im, d, t, 'sera', 0); ospedale(d, 10, 150, 122, 88, True); d.rectangle((244, 98, 306, 150), fill=(250, 226, 170), outline=NERO); d.polygon([(236, 98), (314, 98), (275, 70)], fill=(200, 92, 66), outline=NERO); porta(d, 264, 150, 22, 38, LEG['d'], 1)
    for i in range(9):
        v = (t * .24 + i * .125) % 1.12; x = 104 + v * 170; i < 9 and v < 1 and pers(im, x, 164 + i % 2 * 5, VEST[i % 6][0], VEST[i % 6][1], VEST[i % 6][2], int(t * 7 + i) % 2, k=2, p=PEL4[i % 4])
    if t > b: met(im, 176, 148, amb(t, False, umore=1), k=.85); orologio(ImageDraw.Draw(im), 176, 80, 20, t * 90)
[ev('c7', .2 + i * .25, 'passo', i) for i in range(20)]; ev('c7', fr('c7')[0][1][0] + .2, 'spento')
