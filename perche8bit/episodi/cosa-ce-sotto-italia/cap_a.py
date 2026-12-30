from base import *
# ------------------------------------------------ Venezia in sezione, larga
WL = 104
def _citta(notte):
    a = .75 if notte else .3; L = []
    for i, (w, p, fh, mu, n, x) in enumerate([(32, 3, 13, 0, 3, -2), (28, 2, 14, 1, 3, 31), (34, 3, 12, 3, 4, 60), (26, 2, 14, 2, 3, 142), (32, 3, 13, 1, 3, 169), (28, 2, 15, 0, 3, 202), (30, 3, 12, 3, 3, 268), (26, 2, 14, 2, 3, 299)]):
        q = palazzo(w, p, fh, mu, n, acc=a, seed=i + 60); L.append((tn(q) if notte else q, x))
    return L
def tn(p):
    a = np.asarray(p).astype(float).copy(); lum = (a[..., 0] > 240) & (a[..., 1] > 200) & (a[..., 2] < 140); b = a.copy(); b[..., 0] *= .55; b[..., 1] *= .55; b[..., 2] = np.minimum(255, b[..., 2] * .75 + 22); b[lum] = a[lum]
    return Image.fromarray(b.astype('u1'), 'RGBA')
CC_T, CC_N = _citta(False), _citta(True); CAMP2 = campanile(78); GON = gondola(); GON_N = tn(GON)
LU = Image.new('RGBA', (18, 18)); _q = ImageDraw.Draw(LU); _q.ellipse((0, 0, 16, 16), fill=(252, 244, 206, 255)); _q.ellipse((-5, -3, 11, 13), fill=(0, 0, 0, 0))
ISO = [(0, 95), (141, 232), (267, 320)]
def venezia(im, d, t, notte=False, luce=1.0, gente=False):
    cielo(im, CN if notte else CT, WL + 6)
    if notte: stelline(d, t); paste(im, LU, 246, 50)
    else:
        d.ellipse((94, 48, 142, 96), fill=(255, 236, 160))
        for i, k in enumerate((70, 77, 83, 88, 92)): d.rectangle((90, k, 146, k + (i + 2) // 2), fill=(248, 156, 96))
    paste(im, scuro(CAMP2, .55 if notte else .8), 109, WL - 74)
    for p, x in (CC_N if notte else CC_T): paste(im, p, x, WL + 1 - p.height)
    im.paste(FAN.crop((0, 0, W, H)), (0, WL + 12))
    acqua(d, 0, W - 1, WL, WL + 20, t, *((BLU, BLU2, AZZ) if notte else (BLU2, AZZ, GIALLO)))
    for x in range(W): d.line((x, WL + 19 + (x * 7 % 3), x, WL + 22), fill=FANGO_L)
    paste(im, GON_N if notte else GON, 95 + t * 1.2, WL - 17 + round(math.sin(t * 3))); paste(im, GON_N if notte else GON, 226 - t * .8 % 30, WL - 17 + round(math.sin(t * 3 + 2)))
    for x0, x1 in ISO:
        im.paste(FAN.crop((x0, 30, x1, 60)), (x0, WL + 10))
        for i, x in enumerate(range(x0, x1, 15)): pietra(d, x, WL, min(15, x1 - x), 6, i + x0)
        tavola(d, x0, WL + 6, x1 - x0, 3); tavola(d, x0, WL + 9, x1 - x0, 3)
        for riga, (dx, k, L) in enumerate(((5, .5, 48), (0, 1.0, 54))):
            for i in range((x1 - x0) // 10 + 1):
                x = x0 + dx + i * 10 + 1
                if x + 8 <= x1 or x1 == 320: paste(im, palo(L - (i * 7 + riga * 5) % 12, 9, i + riga * 9 + x0 % 5, k * luce), x, WL + 12)
def i1(im, d, t, T, F): venezia(im, d, t, luce=.45 + .6 * ease(t / 1.2)); text(d, 'VENEZIA', 160, 164, BIANCO, 8, 'c', NERO)
# ------------------------------------------------ menu a 4 livelli
def riquadri(im, d, t, sel=-1, buio=()):
    import cap_b, cap_c, cap_d
    im.paste((22, 20, 40), (0, 0, W, H)); S = [('VENEZIA', i1, (60, 84)), ('PISA', cap_b.i3, (58, 58)), ('NAPOLI', cap_c.i2, (84, 66)), ('ROMA', cap_d.i4, (82, 62))]
    for k, (n, f, (cx, cy)) in enumerate(S):
        x, y = 6 + (k % 2) * 156, 46 + (k // 2) * 67; v = Image.new('RGB', (W, H)); f(v, ImageDraw.Draw(v), t + 2, 5, [(0, 1)] * 4); v = v.crop((cx, cy, cx + 152, cy + 62))
        if k in buio: v = scuro(v, .3)
        im.paste(v, (x, y)); c = GIALLO if k == sel else BIANCO; d.rectangle((x - 1, y - 1, x + 152, y + 62), outline=c); d.rectangle((x - 2, y - 2, x + 153, y + 63), outline=c if k == sel else NERO)
        cartello(d, x + 76, y + 51, f'{k + 1} {n}', c)
def i5(im, d, t, T, F): riquadri(im, d, t, int(max(0, t - .3) / .55) % 4 if t < 2.6 else -1)
def i6(im, d, t, T, F):
    im.paste(MAPPA, (0, 0)); im.paste(scuro(im, .55), (0, 0)); fin = F[1][1]; ap = 1 - ease((t - fin - .1) / .5); giu = max(0, t - fin - .75) * 90
    d.rectangle((143, 100, 177, 180), fill=(26, 24, 40)); d.line((143, 100, 143, 180), fill=GRIG2); d.line((177, 100, 177, 180), fill=GRIG2); d.line((160, 100, 160, 140 + giu), fill=GRIGIO)
    ascensore(im, d, 160, int(160 + giu), ap); s = 0 if t > .35 else round(30 * (1 - ease(t / .35)))
    text(d, "COSA C'È SOTTO", 160, 52 - s, BIANCO, 16, 'c', NERO); text(d, "L'ITALIA?", 160, 74 - s, GIALLO, 16, 'c', NERO)
    if t < fin and int(t * 3) % 2: text(d, 'premi start', 160, 98, BIANCO, 8, 'c', NERO)
ev('i6', .3, 'boom'); ev('i6', fr('i6')[0][1][1] + .1, 'premio'); ev('i6', fr('i6')[0][1][1] + .75, 'ascensore')
for k, s in enumerate(('i1', 'i2', 'i3', 'i4')): ev(s, 0, 'boom')
def tappa(k, nome, su=False):
    def f(im, d, t, T, F):
        im.paste(MAPPA, (0, 0)); ks = list(CIT); prec = ks[k - 1] if k else None; ord_ = ['VENEZIA', 'PISA', 'NAPOLI', 'ROMA']; x, y = geo(*CIT[nome])
        for n in ord_: a, b = geo(*CIT[n]); d.rectangle((a - 2, b - 2, a + 2, b + 2), fill=NERO); d.rectangle((a - 1, b - 1, a + 1, b + 1), fill=BIANCO)
        if k:
            a, b = geo(*CIT[ord_[k - 1]]); u = ease(t / .9)
            for i in range(0, 20):
                if i / 20 <= u and i % 2 == 0: d.rectangle((a + (x - a) * i / 20, b + (y - b) * i / 20, a + (x - a) * i / 20 + 1, b + (y - b) * i / 20 + 1), fill=ROSSO)
        if t > (.8 if k else .2):
            j = abs(math.sin(t * 5)) * 3; r = 4 + (t * 12) % 12; d.ellipse((x - r, y - r, x + r, y + r), outline=GIALLO); d.polygon([(x - 5, y - 13 - j), (x + 5, y - 13 - j), (x, y - 3 - j)], fill=ROSSO); d.ellipse((x - 5, y - 19 - j, x + 5, y - 9 - j), fill=ROSSO); d.rectangle((x - 1, y - 15 - j, x + 1, y - 13 - j), fill=BIANCO)
        d.rectangle((206, 44, 262, 180), fill=(30, 26, 40)); im.paste(FAN.crop((40, 0, 63, 140)), (206, 60)); im.paste(FAN.crop((80, 0, 103, 140)), (240, 60)); d.rectangle((206, 58, 228, 61), fill=ERBA); d.rectangle((240, 58, 262, 61), fill=ERBA); d.rectangle((206, 44, 228, 57), fill=(104, 184, 244)); d.rectangle((240, 44, 262, 57), fill=(104, 184, 244))
        for y_ in range(44, 180, 8): d.line((229, y_ + int(t * 60) % 8, 229, y_ + 4 + int(t * 60) % 8), fill=GRIG2); d.line((239, y_ + int(t * 60) % 8, 239, y_ + 4 + int(t * 60) % 8), fill=GRIG2)
        u = ease((t - .5) / (T - .9)); yy = int((168 - 90 * u) if su and t < .4 else 78 + 90 * u); d.line((234, 44, 234, yy - 26), fill=GRIGIO); ascensore(im, d, 234, yy)
        cartello(d, 292, 90, f'-{int(u * 40)} m', GIALLO); cartello(d, 292, 60, f'liv.{k + 1}', BIANCO)
        if t > .3: text(d, nome, 104 if k != 3 else 104, 160, GIALLO, 16, 'c', NERO)
    return f
m1 = tappa(0, 'VENEZIA'); m2 = tappa(1, 'PISA', True); m3 = tappa(2, 'NAPOLI'); m4 = tappa(3, 'ROMA')
for m in ('m1', 'm2', 'm3', 'm4'): ev(m, .3, 'moneta', 4); ev(m, .5, 'ascensore')
# ------------------------------------------------ Venezia
def v1(im, d, t, T, F):
    G = 96; cielo(im, CG, G + 4); nuvole(d, t); r = random.Random(3)
    for i, (w, p, mu) in enumerate(((12, 2, 0), (10, 2, 3), (12, 3, 1), (9, 2, 2), (12, 2, 3), (10, 3, 0))): q = palazzo(w, p, 9, mu, 2, seed=i + 5); paste(im, scuro(q, .92), 126 + i * 12, G - q.height + 1)
    paste(im, scuro(campanile(44), .9), 168, G - 44)
    im.paste(FAN.crop((0, 0, W, H)), (0, G + 16)); acqua(d, 0, W - 1, G, G + 18, t)
    for x in range(W): d.line((x, G + 17 + (x * 7 % 3), x, G + 20), fill=FANGO_L)
    paste(im, GON, 40 + t * 4, G - 17 + round(math.sin(t * 3))); u = t - F[1][0]
    if u > 0:
        for i in range(3): freccia(d, 60 + i * 100, 126 + int(u * 16) % 8, 'giu')
        n = 'niente roccia' if t < F[1][0] + (F[1][1] - F[1][0]) * .62 else 'FANGO'
        text(d, n, 160, 146, BIANCO if n[0] == 'n' else GIALLO, 8 if n[0] == 'n' else 16, 'c', NERO)
    targa(d, 1, 'VENEZIA')
CASA = palazzo(44, 2, 24, 1, 3, gr=True, seed=11)
def v2(im, d, t, T, F):
    M = 118; cielo(im, CG, M + 2); nuvole(d, t); c0 = F[0][1] - .75; aff = F[1][0]
    for x, w in ((0, 90), (220, 110)): d.rectangle((x, M - 5, x + w, M), fill=(110, 160, 130)); d.line((x + 4, M - 6, x + w - 6, M - 6), fill=(140, 190, 140))
    im.paste(FAN.crop((40, 0, 40 + W, H)), (0, M))
    if t < c0: yb = M - 150 * (1 - min(1, max(0, (t - c0 + .5) / .5)) ** 2) - 40 * (t < c0 - .5)
    elif t < aff: yb = M + 5 + 2 * math.sin((t - c0) * 16) * math.exp(-(t - c0) * 4)
    else: yb = M + 5 + 64 * ease((t - aff) / 1.7)
    if t > c0 - .5:
        x = 138 + (round(1.5 * math.sin(t * 9)) if aff < t < aff + 1.6 else 0); ct = yb - CASA.height; im2 = CASA
        paste(im, im2, x, ct); a = CASA.crop((0, max(0, min(CASA.height, int(M - ct))), CASA.width, CASA.height))
        if a.height > 0 and yb > M:
            q = max(M, int(ct)); im.paste(FAN.crop((40 + x, 0, 40 + x + CASA.width, q + a.height - M)), (x, M)); g = np.asarray(a).astype(float).copy(); g[..., :3] = g[..., :3] * .3 + np.array(FANGO) * .7; paste(im, Image.fromarray(g.astype('u1'), 'RGBA'), x, q)
        if t < aff + .7: gx, gy, f = x + 14, ct + 3, 0
        else: u = t - aff - .7; gx, gy, f = x + 14 + u * 44, ct + 3 - u * 26 if False else M - 40 - u * 30, int(t * 9) % 2
        paste(im, spr(GABBIANO[f], P), gx, gy)
    polvere(d, 160, M, t - c0, 18, (122, 98, 80), 70)
    for i in range(26):
        u = (t - aff - i * .07)
        if 0 < u < .7: bx = 136 + (i * 37) % 50; yy = M + 12 - u * 24; d.ellipse((bx - 2, yy - 2, bx + 2, yy + 2), outline=(190, 160, 136))
    for x in (8, 14, 20, 300, 306, 312): s = round(math.sin(t * 2 + x)); d.line((x, M, x + s, M - 16), fill=(92, 140, 84)); d.rectangle((x + s - 1, M - 20, x + s, M - 15), fill=(146, 90, 48))
    otto(im, 60, M + 1, 2 if t > c0 and t < aff + 1 else 0)
    g = t - aff - 1.0
    if g > 0 and int(g * 5) % 5 != 4: text(d, 'GAME OVER', 160, 74, ROSSO, 16, 'c', NERO)
ev('v2', fr('v2')[0][0][1] - 1.25, 'caduta'); ev('v2', fr('v2')[0][0][1] - .75, 'splat'); ev('v2', fr('v2')[0][1][0], 'gorgo'); ev('v2', fr('v2')[0][1][0] + 1.0, 'gameover')
def tronco_or(L, punta, w=16):
    p = palo(L, w, 3).copy(); a = np.array(p)
    if punta < 1:
        base = np.array(palo(L + 30, w, 3)); a2 = base[:L].copy(); tip = int(punta * w); a[:] = a2; r0 = np.array(palo(L, w, 3)); a[L - max(1, tip):] = np.where(r0[L - max(1, tip):, :, 3:] > 0, a2[L - max(1, tip):], 0); a[L - 1, :, :3] = LEG['o'] if tip == 0 else a[L - 1, :, :3]
    return Image.fromarray(a).transpose(Image.ROTATE_90)
def v3(im, d, t, T, F):
    G = 142; cielo(im, CG, G); nuvole(d, t); bordo(d, G); im.paste(FAN.crop((0, 0, W, 60)), (0, G + 6)); r = random.Random(4)
    for i in range(9): x = 214 + i * 13; h = 40 + i * 7 % 18; d.rectangle((x + 5, G - h // 2, x + 8, G), fill=LEG['d']); d.polygon([(x - 3, G - 8), (x + 16, G - 8), (x + 6, G - h - 16)], fill=(37, 113, 88)); d.polygon([(x - 1, G - 24), (x + 14, G - 24), (x + 6, G - h - 22)], fill=(76, 160, 96))
    s = F[1][0]; pu = ease((t - s - (F[1][1] - s) * .35) / 1.6)
    if t < s:   # idea!
        for i, x in enumerate((70, 100, 130)): paste(im, spr(OPERAIO_SU if t > .9 and i == 1 else OPERAIO_FERMO, P), x, G - 15)
        if t > .7: d.ellipse((98, 86, 112, 100), fill=GIALLO); d.rectangle((102, 100, 108, 104), fill=GRIGIO); scintille(d, 105, 93, (t - .7) % .5, 8, GIALLO, 90)
    else:
        for x in (74, 158): d.line((x - 8, G, x + 6, G - 26), fill=LEG['s'], width=2); d.line((x + 8, G, x - 6, G - 26), fill=LEG['s'], width=2)
        tr = tronco_or(130, pu); paste(im, tr, 52, G - 40); colpo = (t * 2.6) % 1; o = spr(OPERAIO_SU if colpo < .55 else OPERAIO_GIU, P, True); paste(im, o, 186, G - 15)
        ax, ay = (184, G - 28) if colpo < .55 else (180, G - 12); d.line((ax + 6, ay + 6, ax, ay), fill=LEG['l']); d.rectangle((ax - 4, ay - 2, ax, ay + 3), fill=GRIGIO)
        if pu < 1:
            for i in range(6): u = (colpo + i * .17) % 1; d.rectangle((178 - i * 5 * u, G - 30 - 20 * u + 50 * u * u, 180 - i * 5 * u, G - 29 - 20 * u + 50 * u * u), fill=LEG['l'])
        else: scintille(d, 182, G - 32, (t * 1.3) % .6, 6)
    otto(im, 26, G + 1)
for i in range(8): ev('v3', fr('v3')[0][1][0] + .22 + i * .385, 'pianta', i % 3)
# battipalo
_n = fr('v4'); VC = [(.7 + i * .6) for i in range(int((_n[1] - .8) / .6))]
def v4(im, d, t, T, F):
    AQ, LE, LP = 128, 144, 40; cielo(im, CG, AQ + 4); nuvole(d, t); fatti = [i for i, c in enumerate(VC) if c <= t]; nf = len(fatti); canta = t > F[2][0]
    k = nf // 2; meta = nf % 2; ult = VC[nf - 1] if nf else -9; pross = VC[nf] if nf < len(VC) else t + 1; sx = 0
    kk = k if meta == 0 else k; sc = (k - (1 - ease((t - ult - .05) / .3)) if (meta == 0 and nf) else k) * 11
    tr = scuoti(t, VC); im.paste(FAN.crop((int(sc), 0, int(sc) + W, 60)), (0, LE + tr)); acqua(d, 0, W - 1, AQ + tr, LE + tr, t)
    for i in range(k + 1):
        x = 160 - 5 + i * 11 - sc; su = LE - 40
        if i < k: y = LE + 1
        else: y = su + (LE + 1 - su) * (meta / 2)
        if i == k - 1 and meta == 0: y -= (LE + 1 - su) / 2 * (1 - ease((t - ult) / .06))
        if i == k and meta == 1: y -= (LE + 1 - su) / 2 * (1 - ease((t - ult) / .06))
        if -12 < x < W: paste(im, palo(LP - i * 5 % 9, 9, i), x, y + tr)
    for x0, x1 in ((80, 144), (176, 240)):
        for x in (x0 + 5, x1 - 7): d.rectangle((x, AQ - 4, x + 2, LE + 3), fill=LEG['s'])
        tavola(d, x0, AQ - 7, x1 - x0, 4)
    u = min(1, max(0, (t - (ult if nf else 0)) / max(.05, pross - (ult if nf else 0)))); base = LE - 40 + 41 * (meta / 2); s0 = LE + 1 if meta == 0 and nf else base; cima = 66
    yy = s0 - (s0 - cima) * ease(u / .62) if u < .62 else base - (base - cima) * (1 - ((u - .62) / .38) ** 2.2); y = int(yy) - 13 + tr
    for a, b in ((147, 142), (172, 177)): d.line((b, AQ - 7, a, 46), fill=LEG['o']); d.line((b + 1, AQ - 7, a + 1, 46), fill=LEG['m'])
    tavola(d, 141, 44, 38, 4); d.ellipse((156, 42, 163, 49), fill=GRIGIO); FU = (232, 206, 150); d.line((159, 49, 159, y), fill=FU)
    d.rectangle((152, y, 167, y + 12), fill=LEG['s']); d.rectangle((153, y + 1, 165, y + 11), fill=LEG['d']); d.rectangle((152, y + 3, 167, y + 4), fill=GRIG2); d.rectangle((152, y + 9, 167, y + 10), fill=GRIG2)
    alto = u > .3 and u < .75
    for x, fl, xc in ((132, False, 156), (178, True, 163)): paste(im, spr(OPERAIO_GIU if alto else OPERAIO_SU, P, fl), x, AQ - 23); d.line((x + (9 if not fl else 0), AQ - 23 + (10 if alto else 0), xc, 46), fill=FU)
    for i, x in enumerate((88, 106, 206, 224)):
        fl = x > 160; b = round(abs(math.sin(t * 5.2 + i))) if canta else 0; paste(im, spr(OPERAIO_SU if canta and int(t * 1.7 + i) % 2 else OPERAIO_FERMO, P, fl), x, AQ - 23 - b)
        if canta:
            v = (t * .8 + i * .27) % 1; nx, ny = x + 4 + 6 * math.sin(v * 6 + i), AQ - 30 - v * 34; c = (GIALLO, CIANO, VERDE, BIANCO)[i]; d.rectangle((nx, ny + 5, nx + 2, ny + 7), fill=c); d.line((nx + 2, ny, nx + 2, ny + 6), fill=c); d.line((nx + 2, ny, nx + 5, ny + 1), fill=c)
    scintille(d, 160, int(yy) + 1, t - ult)
    cartello(d, 292, 60, f'x {k:03d}', GIALLO, NERO, 8, GIALLO)
for i, c in enumerate(VC): ev('v4', c, 'toc', i % 4)
for i in range(1, len(VC), 2): ev('v4', VC[i], 'moneta', i // 2)
ORD = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1), (1, 1)]
def testa(d, x, y, r, seed=0):
    d.ellipse((x - r, y - r, x + r, y + r), fill=LEG['o']); d.ellipse((x - r + 1, y - r + 1, x + r - 1, y + r - 1), fill=LEG['s']); d.ellipse((x - r + 3, y - r + 3, x + r - 3, y + r - 3), fill=(238, 196, 132))
    for q in (r - 6, r - 9):
        if q > 0: d.ellipse((x - q, y - q, x + q, y + q), outline=(190, 134, 76))
    d.point((x, y), fill=LEG['s'])
def v5(im, d, t, T, F):
    im.paste(FAN.crop((100, 60, 100 + W, 60 + H)), (0, 0)); x0, y0, L = 104, 56, 111; im.paste(terra(L, L, 21, (84, 66, 66), (106, 84, 78), (66, 50, 54)), (x0, y0))
    for i in range(-3, 6):
        for j in range(0, 4):
            if not (0 <= i < 3 and j < 3): x, y = x0 + 18 + i * 37, y0 + 18 + j * 37; d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=(36, 26, 32)); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(104, 78, 66)); d.ellipse((x - 5, y - 5, x + 5, y + 5), outline=(82, 60, 54))
    k = int(t * 6)
    for i in range(0, L, 6):
        c = BIANCO if (i // 6 + k) % 2 else GIALLO; d.line((x0 + i, y0, x0 + i + 3, y0), fill=c); d.line((x0 + i, y0 + L, x0 + i + 3, y0 + L), fill=c); d.line((x0, y0 + i, x0, y0 + i + 3), fill=c); d.line((x0 + L, y0 + i, x0 + L, y0 + i + 3), fill=c)
    n = 0
    for m, (i, j) in enumerate(ORD):
        u = t - .4 - m * .27
        if u > 0: n += 1; testa(d, x0 + 18 + i * 37, y0 + 18 + j * 37, 11 + (3 if u < .06 else 0), m)
    cartello(d, 160, 46, '1 metro', GIALLO); cartello(d, 252, 108, '1 metro', GIALLO); text(d, str(n), 60, 98, BIANCO if n < 9 else GIALLO, 16, 'c', NERO)
for m in range(9): ev('v5', .4 + m * .27, 'pianta', m)
PON = ponte()
def v6(im, d, t, T, F):
    A_ = 112; cielo(im, CT, A_ + 6)
    for i, (x, w, mu) in enumerate(((-4, 28, 1), (26, 30, 3), (58, 24, 0), (236, 26, 2), (264, 28, 1), (294, 30, 0))): q = palazzo(w, 3, 13, mu, 3, acc=.4, seed=21 + i); paste(im, scuro(q, .8), x, A_ - q.height + 1)
    im.paste(FAN.crop((20, 0, 20 + W, H)), (0, A_ + 10)); acqua(d, 0, W - 1, A_, A_ + 18, t, BLU2, AZZ, GIALLO); paste(im, PON, 94, A_ - 60); paste(im, GON, 118 + t * 7, A_ - 17 + round(math.sin(t * 3)))
    for x in range(W): d.line((x, A_ + 17 + (x * 7 % 3), x, A_ + 20), fill=FANGO_L)
    fin = F[0][1]; q = ease((t - .5) / (fin - 1))
    for x0, x1 in ((82, 142), (178, 238)):
        im.paste(FAN.crop((x0, 30, x1, 60)), (x0, A_ + 4))
        for i, x in enumerate(range(x0, x1, 15)): pietra(d, x, A_, 15, 6, i)
        tavola(d, x0, A_ + 6, x1 - x0, 3)
        for riga, (dx, k, L) in enumerate(((3, .45, 40), (0, 1.0, 46))):
            for i in range(10):
                x = x0 + dx + i * 6; g = ease((q * 1.35 - (i + riga * 10) / 20) / .3)
                if g > 0 and x + 6 <= x1 + 1: p = palo(L - (i * 5 + riga * 3) % 10, 6, i + riga * 9, k); h = max(2, int(p.height * g)); paste(im, p.crop((0, p.height - h, 6, p.height)), x, A_ + 9)
    n = int(10000 * ease((t - .5) / (fin - 1.0))); s = '10.000+' if t > fin - .5 else f'{n // 1000}.{n % 1000:03d}' if n >= 1000 else str(n); text(d, s, 160, 152, GIALLO, 16, 'c', NERO); text(d, 'tronchi', 160, 170, BIANCO, 8, 'c', NERO)
_f = fr('v6')[0][0][1]
for i in range(20): ev('v6', .5 + (_f - 1) * i / 20, 'sale', i)
ev('v6', _f - .5, 'premio')
_r = np.random.RandomState(4); _sx, _sy, _sc = _r.randint(0, W, 80), _r.randint(0, 50, 80), _r.randint(0, 3, 80); _yy, _xx = np.mgrid[0:50, 0:W]; _dd = np.stack([np.hypot((_xx - a) * .8, (_yy - b) * 1.25) for a, b in zip(_sx, _sy)]); _o = np.sort(_dd, 0)
_roc = np.array([(84, 90, 112), (96, 102, 126), (74, 78, 100)], 'u1')[_sc[_dd.argmin(0)]]; _e = (_o[1] - _o[0]) < 1.5; _roc[_e] = (48, 50, 68); _roc[np.roll(_e, 1, 0) & ~_e] = (134, 142, 166); ROCCIA = Image.fromarray(_roc)
def strappo(im, d, y):
    im.paste(ROCCIA, (0, y + 4))
    for x in range(W): z = abs((x + 6) % 12 - 6); d.line((x, y + z - 1, x, y + z + 3), fill=NERO); d.point((x, y + z - 1), fill=BIANCO); d.point((x, y + z + 3), fill=BIANCO)
def v7(im, d, t, T, F):
    G = 84; cielo(im, CG, G); nuvole(d, t); im.paste(FAN.crop((60, 0, 60 + W, H)), (0, G)); d.line((0, G, W, G), fill=(140, 112, 90)); s = 11
    for i, x in enumerate(range(96, 300, 11)):
        L = (1, 2.5, 3.5, 1.5, 3, 2, 3.5, 2.5, 1.2, 3, 2, 3.5)[i % 12]; h = int(L * s * ease((t - .5 - i * .05) / .4))
        if h > 9: paste(im, palo(h, 7, x), x, G)
    paste(im, spr(OPERAIO_SU if t > F[2][0] and int(t * 3) % 2 else OPERAIO_FERMO, P), 40, G - 15); otto(im, 62, G + 1, 2 if t > F[2][0] and int(t * 3) % 2 == 0 else 0)
    if t > F[1][0]:
        for m in range(4): d.line((83, G + m * s, 87, G + m * s), fill=GIALLO)
        quota(d, 85, G, G + int(3.5 * s), '3,5 m')
    u = t - F[1][0] - (F[1][1] - F[1][0]) * .5
    if u > 0:
        strappo(im, d, 152); text(d, 'la roccia è molto più in basso', 160, 138, BIANCO, 8, 'c', NERO)
        for i in range(3): freccia(d, 100 + i * 60, 124 + int(t * 12) % 6, 'giu', (190, 168, 156), 4)
    if t > F[2][0]: text(d, '?', 51, 52 - abs(math.sin(t * 5)) * 3, GIALLO, 16, 'c', NERO)
ev('v7', .5, 'pianta', 3); ev('v7', fr('v7')[0][1][0], 'moneta', 2); ev('v7', fr('v7')[0][1][0] + 1.6, 'boom')
_R = random.Random(6); GR = [(_R.random(), _R.random()) for _ in range(900)]
def v8(im, d, t, T, F):
    G = 92; cielo(im, CG, G); nuvole(d, t, ((20, 52), (250, 60))); s1 = F[1][0]; k = ease((t - s1) / (F[1][1] - s1)); imp = F[1][1] + .35; tr = scuoti(t, [imp], .12) * 2; im.paste((58, 44, 50), (0, G, W, H))
    c = tuple(int(a + (b - a) * k) for a, b in zip((74, 56, 58), (150, 114, 80))); d.rectangle((40, G + tr, 280, H), fill=c)
    for i, (a, b) in enumerate(GR):
        ce = int(a * 8); u = a * 8 - ce; x0 = 40 + ce * 30; q = (u - .5) * 30; xl = x0 + u * 30; x = xl + (x0 + 15 + math.copysign(8 + abs(q) / 15 * 6.4, q) - xl) * k; y = G + 4 + b * 82 + (1 - k) * 3 * math.sin(t * 3 + i)
        d.rectangle((x, y + tr, x + 1, y + 1 + tr), fill=([(214, 176, 124), (120, 90, 70), (182, 146, 100)] if k > .5 else [(110, 86, 80), (58, 44, 50), (94, 74, 72)])[i % 3])
    for i in range(8):
        g = ease((t - .15 - i * .14) / .28)
        if g > 0: paste(im, palo(76 - i * 7 % 12, 15, i + 2), 40 + i * 30 + 8, G - 110 * (1 - g) + tr)
    if s1 < t < F[1][1] + .2 and int(t * 5) % 2 == 0:
        for i in range(1, 8): text(d, '><', 40 + i * 30, 128, BIANCO, 8, 'c', NERO)
    u = (t - imp + .4) / .4
    if u > 0: y = G - 34 - 80 * (1 - min(1, u) ** 2) + tr; pietra(d, 112, int(y), 96, 34, 4); text(d, 'PESO', 160, int(y) + 9, (90, 90, 110), 16, 'c')
    polvere(d, 160, G, t - imp, 14, w=110)
    if t > imp + .3: text(d, 'TIENE!', 160, 156, VERDE, 16, 'c', NERO)
_f = fr('v8')[0]
for i in range(8): ev('v8', .3 + i * .14, 'pianta', i)
ev('v8', _f[1][1] - .05, 'caduta'); ev('v8', _f[1][1] + .35, 'masso'); ev('v8', _f[1][1] + .7, 'premio')
WP = 110; PIA = [piano(WP, 24, MURI[0], 5, True, (), 31 + i, porta=(i == 0)) for i in range(3)]; TET = tetto(WP, MURI[0], 10); _f = fr('v9'); T0 = _f[0][1][0]
TV = [.7 + i * .15 for i in range(4)]; SS = [1.6 + i * .11 for i in range(14)]; PP = [T0 + .2, T0 + .7, T0 + 1.2]; TT = T0 + 1.65
def v9(im, d, t, T, F):
    B = 136; X = 105; cielo(im, CT, B + 8); paste(im, scuro(CAMP2, .62), 60, B + 6 - 78)
    for i, x in enumerate((-4, 28, 232, 262, 292)): q = palazzo(28, 3, 12, (i * 2 + 1) % 5, 3, seed=i + 70); paste(im, scuro(q, .7), x, B + 5 - q.height)
    tr = scuoti(t, SS + PP + [TT], .06); im.paste(FAN.crop((90, 0, 90 + W, 60)), (0, B + 20)); acqua(d, 0, W - 1, B + 4, B + 22, t, BLU2, AZZ, GIALLO); im.paste(FAN.crop((90, 20, 90 + WP + 8, 60)), (X - 4, B + 16))
    for i in range(11): paste(im, palo(50, 9, i), X + 1 + i * 10, B + 18 + tr)
    for i, q in enumerate(TV):
        u = ease((t - q) / .25)
        if u > 0: sx = -1 if i % 2 == 0 else 1; tavola(d, int(X - 2 + (0 if sx < 0 else WP // 2 + 2) + sx * 160 * (1 - u)), B + 14 - (i // 2) * 4 + tr, WP // 2 + 2)
    for i, q in enumerate(SS):
        u = (t - q + .2) / .2
        if u > 0: pietra(d, X - 1 + (i % 7) * 16, int(B + 5 - (i // 7) * 5 - 80 * (1 - min(1, u) ** 2)) + tr, 16, 5, i)
    for i, q in enumerate(PP):
        u = (t - q + .25) / .25
        if u > 0:
            f = PIA[i].copy()
            for w in range(5):
                if t > TT + .4 + (i * 5 + w) * .07 and not (i == 0 and w == 2): a = finestra(True, True); f.paste(a, (round((w + .5) * WP / 5 - 4.5), 4), a)
            paste(im, f, X, B - (i + 1) * 24 - 110 * (1 - min(1, u) ** 2) + tr)
    u = (t - TT + .25) / .25
    if u > 0: paste(im, TET, X - 2, B - 72 - TET.height - 90 * (1 - min(1, u) ** 2) + tr)
    q = t - TT - .4
    if q > 0:
        for i in range(50): a = (i * 37 % 100) / 100; yy = 40 + ((i * 53 % 120) + q * (30 + i % 40)) % 100; xx = (i * 71) % W + 4 * math.sin(q * 4 + i); d.rectangle((xx, yy, xx + 1, yy + 1), fill=(GIALLO, ROSSO, VERDE, CIANO, BIANCO)[i % 5])
for q in TV: ev('v9', q + .2, 'pianta', 2)
for i, q in enumerate(SS): ev('v9', q, 'sasso', i)
for i, q in enumerate(PP + [TT]): ev('v9', q, 'masso', i)
ev('v9', TT + .4, 'premio')
_f = fr('v10')[0]; MO = [1.3, 1.7, 2.1, 2.5]; GIU = _f[1][0] + 1.0
def v10(im, d, t, T, F):
    cam = 44 * ease((t - GIU + .3) / .9); G = int(116 - cam); X = 150; im.paste((38, 44, 92), (0, 0, W, H)); im.paste(sfuma(W, 130, [(38, 44, 92), (50, 74, 140), (74, 120, 190), (128, 176, 214)]), (0, G - 130)); nuvole(d, t, ((14, G - 52), (240, G - 60)), (170, 200, 226))
    im.paste(FAN.crop((130, 0, 130 + W, H + 20)), (0, G)); d.line((0, G, W, G), fill=(140, 112, 90)); q = palo(128, 20, 5).copy(); dq = ImageDraw.Draw(q)
    for i, m in enumerate(MO):
        if t > m: y = 26 + i * 5; dq.ellipse((-6 - i, y - 3, 3 + i // 2, y + 6), fill=(0, 0, 0, 0)); dq.ellipse((16 - i // 2, y + 2, 26 + i, y + 11), fill=(0, 0, 0, 0))
    paste(im, q, X, G - 50); fra = int(t * 6) % 2; u = t - GIU
    if u < 0:
        a = ease(t / 1.2); mo = t > 1.2 and int(t * 7) % 2; xs = -22 + a * 150 + (3 if mo else 0); xt = 322 - a * 149 - (3 if mo else 0)
        for x, sp in ((xs, spr(FUNGO[fra], CF)), (xt, spr(TARLO[fra], CT_, True))): paste(im, sp.resize((20, 20), 0), x, G - 19)
    else:
        O2 = max(0, 10 - int(u * 4)); ko = u > 2.7; gi = ease(u / 2.4) * 48
        for i, (x, s, k, c) in enumerate(((124, FUNGO, FUNGO_KO, CF), (175, TARLO, TARLO_KO, CT_))):
            sp = spr(k if ko else s[fra], c, i == 1)
            if ko: g = np.asarray(sp).astype(float).copy(); m = g[..., :3].mean(-1, keepdims=True); f = min(1, (u - 2.7) * 2); g[..., :3] = g[..., :3] * (1 - f) + m * f * .8; sp = Image.fromarray(g.astype('u1'), 'RGBA')
            y = G + 4 + gi + (0 if ko else round(math.sin(t * 14 + i))); d.rectangle((x + 1, G + 1, x + 18, y + 8), fill=(44, 34, 42)); paste(im, sp.resize((20, 20), 0), x, y)
            if ko:
                for z in range(3):
                    w = ((u - 2.7) * .7 - z * .3) % 1.2
                    if 0 < w < 1.1: text(d, 'z', x + (-10 if i == 0 else 22) + z * (-4 if i == 0 else 4), int(y - 2 - w * 18), GRIGIO)
        bx, by = 236, 120; d.rectangle((bx - 30, by - 14, bx + 66, by + 14), fill=NERO); d.rectangle((bx - 29, by - 13, bx + 65, by + 13), outline=BIANCO); text(d, 'ossigeno', bx + 18, by - 9, CIANO if O2 > 3 or int(t * 8) % 2 else ROSSO, 8, 'c')
        for i in range(10): d.rectangle((bx - 26 + i * 9, by + 3, bx - 20 + i * 9, by + 9), fill=(VERDE if O2 > 6 else GIALLO if O2 > 3 else ROSSO) if i < O2 else (54, 50, 70))
import arte as _a
CT_ = _a.CT
for i, m in enumerate(MO): ev('v10', m, 'morso', i)
for i in range(10): ev('v10', GIU + (i + 1) / 4, 'ossigeno', i)
ev('v10', GIU + 2.7, 'spento')
def v11(im, d, t, T, F):
    G = 60; s = F[1][0]; b0 = F[1][0]; cielo(im, CT, G + 4); EDI = [(palazzo(26, 1, 13, i % 5, 3, acc=.3, seed=41 + i), i * 29 - 4, y) for i, y in enumerate((1720, 1600, 1500, 1420, 1330, 1240, 1130, 1660, 1450, 1200, 1380))]; an = int(2026 - 1066 * ease((t - s - .3) / (F[1][1] - s - .8)))
    for x in (20, 120, 220, 290): 
        if an < 1300: paste(im, spr(CASONE, CC), x, G - 13)
    for p, x, y in EDI:
        if an > y: paste(im, p, x, G + 1 - p.height)
    im.paste(FAN.crop((30, 0, 30 + W, H)), (0, G)); d.line((0, G, W, G), fill=(140, 112, 90)); g = np.asarray(im).astype(float).copy(); yy, xx = np.mgrid[0:H, 0:W]; L = np.floor(np.clip(1 - np.hypot((xx - 160) / 70, (yy - 112) / 62), 0, 1) * 5) / 5; m = yy > G; g[m] = np.minimum(255, g[m] * (.7 + 1.0 * L[m][:, None])); im.paste(Image.fromarray(g.astype('u1'))); paste(im, palo(84, 21, 5), 150, G + 14)
    v = ease(t / s); x = 230 - v * 56; d.rectangle((x + 12, G + 46, 260, G + 52), fill=(44, 34, 42)); paste(im, spr(BATT[int(t * 2) % 2], CB).resize((16, 12), 0), x, G + 43)
    if t > s * .7 and t < s + 1.5: text(d, '...gnam', x + 26, G + 32, (200, 255, 220), 8, 'c', NERO)
    if t > s: f = t > F[1][1] - .5; text(d, 'anno', 60, 100, BIANCO, 8, 'c', NERO); text(d, '~960' if f else str(an), 60, 112, GIALLO if f else BIANCO, 16, 'c', NERO)
_f = fr('v11')[0]; ev('v11', _f[0][1] - .3, 'morso', 5)
for i in range(22): ev('v11', _f[1][0] + .4 + (_f[1][1] - _f[1][0] - 1) * i / 22, 'indietro', i)
ev('v11', _f[1][1] - .5, 'premio')
FRARI = campanile(92)
def v13(im, d, t, T, F):
    G = 142; cielo(im, CT, G + 2); d.ellipse((40, 70, 96, 126), fill=(255, 236, 160))
    for i, x in enumerate((-4, 34, 74, 206, 246, 286)): q = palazzo(34, 2 + i % 2, 14, (i * 3) % 5, 3, acc=.4, seed=i + 90); paste(im, scuro(q, .85), x, G - q.height + 1)
    u = ease((t - F[1][0] - .8) / 2.6); im.paste(FAN.crop((10, 0, 10 + W, 60)), (0, G)); fr_ = FRARI.resize((FRARI.width * 1, FRARI.height)); y = G - 92 + 4 + u * 6; paste(im, fr_.crop((0, 0, fr_.width, int(G - y))), 134 + (1 if 0 < u < 1 and int(t * 10) % 2 else 0), y)
    d.rectangle((118, G - 1, 166, G + 1), fill=(222, 220, 210)); pietra(d, 116, G, 52, 5, 2)
    for i in range(5): paste(im, palo(28, 9, i), 119 + i * 10, G + 6 + u * 2)
    if u > 0: quota(d, 184, G - 40, G - 40 + 6 + int(u * 8), f'-{int(60 * u)} cm', GIALLO, 'dx'); 
    text(d, 'spostamento esagerato', 312, 170, (170, 150, 146), 8, 'r', NERO); tizio(im, 100, G, 1); otto(im, 80, G + 1, 2 if 0 < u < .8 else 0)
ev('v13', fr('v13')[0][1][0] + .8, 'gorgo')
def v12(im, d, t, T, F):
    venezia(im, d, t, True, .85 + .15 * math.sin(t * 2)); folla(im, [(10, 9), (60, -7), (170, 8), (210, -10), (280, 6), (300, -8)], WL + 1, t)
    if t < F[1][0]: s = '?.???.???'; text(d, s[:max(1, int(t * 6))], 160, 146, GIALLO, 16, 'c', NERO)
    if t > F[2][0]: text(d, 'UN BOSCO NASCOSTO', 160, 146, GIALLO, 16, 'c', NERO)
ev('v12', fr('v12')[0][0][1], 'moneta', 5); ev('v12', fr('v12')[0][2][0], 'boom')
