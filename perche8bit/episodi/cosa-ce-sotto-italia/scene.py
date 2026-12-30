"""Video lungo completo di esempio: quattro capitoli in quattro file. Ogni scena e' una funzione con lo stesso nome dell'id in testo.json."""
from base import *
import cap_a, cap_b, cap_c, cap_d
for _s, _, _ in SCENE:
    for _m in (cap_a, cap_b, cap_c, cap_d):
        if hasattr(_m, _s): globals()[_s] = getattr(_m, _s); break
MUSICA = [('barca', 'i1', 'm2'), ('passeggiata', 'm2', 'm3'), ('vicoli', 'm3', 'm4'), ('antico', 'm4', 'f1'), ('finale', 'f1', None)]
_f = lambda s: fr(s)[0]
MUTI = [('v2', _f('v2')[-1][0], fr('v2')[1]), ('p6', _f('p6')[-1][1], fr('p6')[1]), ('n9', _f('n9')[1][0], fr('n9')[1])]
def miniatura():
    """disegno 320x180: diventa 1280x720"""
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); G = 96; cielo(im, CT, G); d.ellipse((222, 26, 290, 94), fill=(255, 236, 160)); im.paste(scuro(FAN.crop((0, 0, W, H)), .8), (0, G))
    for i, (w, p, mu, x) in enumerate(((30, 2, 0, -4), (30, 2, 3, 27), (32, 2, 1, 58), (30, 2, 2, 92))): q = palazzo(w, p, 14, mu, 3, acc=.4, seed=i + 60); paste(im, q, x, G - q.height + 1)
    cap_b.metti(im, cap_b.T_(8, 5.5), 246, G); bordo(d, G, 124, W); pietra(d, 0, G, 126, 6); tavola(d, 0, G + 6, 126, 4)
    for r_, (dx, k, L) in enumerate(((5, .5, 56), (0, 1.0, 64))):
        for i in range(12): paste(im, palo(L - (i * 7 + r_ * 5) % 14, 9, i + r_ * 9, k), 1 + dx + i * 10, G + 10)
    d.polygon([(168, 118), (300, 118), (314, 174), (154, 174)], fill=(20, 14, 20)); d.line((168, 118, 300, 118), fill=TUF[2])
    m = Image.new('L', (8, 8)); q = ImageDraw.Draw(m); q.fontmode = '1'; q.text((0, 0), '?', font=F8, fill=255); m = m.crop(m.getbbox()).resize((36, 42), 0)
    for a in range(-2, 3):
        for b in range(-2, 4): im.paste(NERO, (216 + a, 126 + b), m)
    im.paste(GIALLO, (216, 126), m); otto(im, 184, 175, 2); d.rectangle((189, 100, 190, 160), fill=GRIGIO)
    grande(im, "COSA C'È", 8, 2, 3, BIANCO); grande(im, 'SOTTO?', 8, 28, 4, GIALLO)
    return im
