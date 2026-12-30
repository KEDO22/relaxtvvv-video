"""Quello che serve a scene.py:  from base import *
Una funzione per scena, con lo stesso nome dell'id in testo.json:   def s1(im, d, t, T, F)
  im, d = immagine e pennello (tela W x H)   t = secondi dall'inizio della scena   T = durata della scena
  F = [(inizio, fine) di ogni frase detta nella scena, in secondi dall'inizio della scena]
ev('s1', secondi, 'effetto', numero) aggiunge un effetto sonoro (elenco in suono.py)."""
from mondo import *
from formato import *
import json, os
def _stima():
    t = 0; o = []
    for s, F, pausa in SCENE:
        a = t; t += .18 if o else .35; L = []
        for f in F: q = len(f) / 14.5; L.append([f, t, t + q]); t += q + .3
        t += .15 + pausa; o.append(dict(id=s, start=a, frasi=L, end=t))
    return o
VERI = os.path.exists(LAV + '/tempi.json')
TL = json.load(open(LAV + '/tempi.json', encoding='utf-8')) if VERI else _stima()
if not VERI: print('ATTENZIONE: tempi stimati, manca ancora la voce')
TEMPI = {s['id']: s for s in TL}; FINE = TL[-1]['end']; EV = []
def ev(sid, t, nome, p=0): EV.append((TEMPI[sid]['start'] + t, nome, p))
def fr(sid): s = TEMPI[sid]; return [(a - s['start'], b - s['start']) for _, a, b in s['frasi']], s['end'] - s['start']
def dialogo(d, g, frasi):
    """la frase che si sta dicendo, scritta nel riquadro in alto a tempo con la voce"""
    cor = None
    for i, (f, a, b) in enumerate(frasi):
        nx = frasi[i + 1][1] if i + 1 < len(frasi) else b + 1.2
        if a - .06 <= g < min(b + .8, nx - .06): cor = (f, a, b)
    if not cor: return
    f, a, b = cor; q = righe(f); n = sum(map(len, q)); v = max(16, n / max(.4, (b - a) * .86))
    if LUNGO: box(d, q, g - a + .1, 4, v, 8, 311, False)
    else: box(d, q, g - a + .1, 30, v, 8, 171, False)
def grande(im, s, x, y, k, c=BIANCO, bordo_=3, al='l'):
    """scritta gigante (titoli e miniature): s ingrandita k volte"""
    t = Image.new('L', (len(s) * 8, 10)); q = ImageDraw.Draw(t); q.fontmode = '1'; q.text((0, 2), s, font=F8, fill=255); t = t.resize((t.width * k, 10 * k), 0)
    if al == 'c': x -= t.width // 2
    for a in range(-bordo_, bordo_ + 1):
        for b in range(-bordo_, bordo_ + 3): im.paste(NERO, (int(x + a), int(y + b)), t)
    im.paste(c, (int(x), int(y)), t)
