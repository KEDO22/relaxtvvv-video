"""Video lungo: un giorno con la Sette, un'ambulanza di base. Giornata e personaggi inventati, numeri veri."""
from base import *
import comune
from importlib import import_module
import os as _o
MOD = [import_module(m) for m in ('cap_a', 'cap_b', 'cap_d', 'cap_e') if _o.path.exists(f'{EP}/{m}.py')]
for _s2, _, _ in SCENE:
    globals()[_s2] = next((getattr(m, _s2) for m in MOD if hasattr(m, _s2)), lambda im, d, t, T, F: None)
MUSICA = [('barca', 'i1', 'i4'), ('giro', 'i4', 'b1'), ('passeggiata', 'b1', 'c1'), ('coda', 'c1', 'd1'), ('sera', 'd1', 'd9'), ('legge', 'd9', 'd11'), ('sera', 'd11', 'e1'), ('tensione', 'e1', 'e8'), ('battito', 'e8', 'e10'), ('porte', 'e10', 'f10'), ('finale', 'f10', None)]
MUTI = [('e6', fr('e6')[0][0][1] - .6, fr('e6')[1])]
BRANI_MIEI = {
 'giro': dict(accordi='G C G D Em C D G', voci=[('B4:1 D5:1 G5:1 D5:3|C5:1 E5:1 G5:1 E5:3|D5:1 G5:1 B5:1 G5:2 D5:1|A5:2 F#5:1 D5:3|E5:1 G5:1 B5:1 E5:3|G5:1 E5:1 C5:1 G4:3|F#5:1 A5:1 D6:1 C6:2 A5:1|G5:5 -:1', .08, .25, 'p')], bat=.028, modo='x'),
 'coda': dict(accordi='Dm Gm Dm A Bb F Gm A', voci=[('D5:3 F5:3|G5:2 F5:1 D5:3|F5:3 A5:3|E5:5 -:1|F5:2 D5:1 Bb4:3|A4:2 C5:1 F5:3|G5:3 Bb5:3|A5:3 E5:3', .08, .5, 'p')], bat=.014, modo='lento'),
 'sera': dict(accordi='Am Em F C Dm Am Bb E', voci=[('E5:1 -:1 C5:1 A4:3|G5:1 -:1 E5:1 B4:3|A5:1 -:1 F5:1 C5:2 F5:1|G5:2 E5:1 C5:3|F5:1 -:1 D5:1 A4:3|E5:1 -:1 C5:1 A4:3|D5:1 F5:1 Bb5:1 F5:3|E5:2 G#5:1 B5:3', .07, .125, 'p')], bat=.018, modo='barca'),
 'legge': dict(accordi='Am Am E E Dm Am E Am', voci=[('A4:2 A4:1 C5:3|B4:2 A4:1 E5:3|G#4:2 B4:1 E5:3|D5:2 C5:1 B4:3|F5:2 E5:1 D5:3|E5:2 C5:1 A4:3|B4:2 D5:1 G#4:3|A4:5 -:1', .085, .5, 'p')], bat=.01, modo='lento', vb=.2),
 'battito': dict(accordi='Am Am F F', voci=[('A4:1 A4:1 -:4|A4:1 A4:1 -:4|F4:1 F4:1 -:4|F4:1 F4:1 -:4', .09, .5, 't')], bat=.01, modo='lento'),
 'porte': dict(accordi='C Em F G Am F Dm G', voci=[('G4:1 C5:1 E5:1 G5:3|B5:2 G5:1 E5:3|A5:1 C6:1 A5:1 F5:3|G5:2 D5:1 B4:3|C5:1 E5:1 A5:1 C6:3|A5:2 F5:1 C5:3|D5:1 F5:1 A5:1 F5:3|G5:2 B5:1 D6:3', .075, .25, 'p')], bat=.024, modo='barca')}
EFFETTI_MIEI = {
 'nino': lambda P, Z, t, p: [P(t + i * .36, (440, 587)[i % 2], .34, .03, .5) for i in range(4)],
 'squillo': lambda P, Z, t, p: [P(t + i * .05, (1320, 1560)[i % 2], .045, .045, .25) for i in range(8)],
 'tasto': lambda P, Z, t, p: (P(t, 697 + p * 80, .14, .05, .5), P(t, 1209 + p * 60, .14, .04, .5)),
 'bip': lambda P, Z, t, p: P(t, 1000, .08, .06, .5),
 'piatto': lambda P, Z, t, p: P(t, 980, 1.3, .05, .5),
 'martello': lambda P, Z, t, p: (P(t, 240, .14, .5, forma='t', f2=80, dec=.05), Z(t, 3000, .08, .2, .02)),
 'pagina': lambda P, Z, t, p: Z(t, 7000, .22, .07, .1),
 'crash': lambda P, Z, t, p: (P(t, 130, .5, .45, forma='t', f2=38, dec=.2), Z(t, 3600, .5, .2, .15))}

def miniatura():
    from comune import carta, amb, met, ImageDraw as _D
    im = Image.new('RGB', (W, H)); carta(im, .1, (0, 0, 0), (0, 0, 0)); im = scuro(im, .62); d = ImageDraw.Draw(im)
    met(im, 206, 176, amb(.1, True, umore=1), k=2.35)
    grande(im, 'PERCHÉ', 8, 4, 4, BIANCO); grande(im, 'NON ARRIVA?', 8, 44, 3, GIALLO)
    return im
