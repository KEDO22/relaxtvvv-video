"""Musica ed effetti in stile console a 8 bit, tutti generati qui (nessun diritto di terzi).
In scene.py:
  MUSICA = [('furtivo', 's1', 's5'), ('mio', 's5', None)]        brano, scena in cui parte, scena in cui finisce (None = fine video)
  BRANI_MIEI = {'mio': dict(accordi='Am F C G', voci=[('A4:2 C5:1 E5:3|...', .085, .25, 'p')], bat=.03, modo='barca')}
  MUTI = [(sid, da, a)]                                          musica quasi ferma per una gag (secondi nella scena)
  EFFETTI_MIEI = {'nome': lambda P, Z, t, p: (P(t, 440, .1, .06, .5), Z(t, 3000, .1, .1, .05))}
Note: nota+ottava:crome, 6 crome per accordo. voce = (melodia, volume, larghezza d'onda .125/.25/.5, 'p' quadra o 't' triangolare). modo: 'barca' | 'x' (ritmico) | 'lento'.
Effetti pronti: boom ascensore caduta splat gorgo gorgo2 gameover toc moneta pianta sale premio masso sasso morso ossigeno spento indietro errore scossa goccia splash sega urlo salto sirena fuoco blip2 passo zip pop click vento"""
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
SR = 48000; O = 2; FS = SR * O; U = .2; rng = np.random.default_rng(3)
S = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'Bb': 10, 'B': 11}
hz = lambda n: 440 * 2 ** ((S[n[:-1]] + 12 * int(n[-1]) - 57) / 12)
def osc(f, n, forma='p', duty=.5, f2=None, vib=0):
    t = np.arange(n) / FS; fr = np.full(n, f) if f2 is None else f * (f2 / f) ** (t / t[-1])
    if vib: fr = fr * (1 + vib * np.sin(2 * np.pi * 5.5 * t) * np.clip(t * 5 - .5, 0, 1))
    p = np.cumsum(fr) / FS % 1; return np.where(p < duty, 1., -1.) + (1 - 2 * duty) if forma == 'p' else np.round((4 * np.abs(p - .5) - 1) * 7.5) / 7.5
def rum(n, rate): k = np.floor(np.arange(n) * rate / FS).astype(int); return rng.choice((-1., 1.), k[-1] + 1)[k]
def env(n, att=.003, dec=None, rel=.02): t = np.arange(n) / FS; e = np.clip(t / att, 0, 1) * np.clip((t[-1] - t) / rel, 0, 1); return e * (np.exp(-t / dec) if dec else 1)
def metti(b, t, x, v):
    i = int(t * FS)
    if 0 <= i < len(b): x = x[:len(b) - i]; b[i:i + len(x)] += (x * v).astype('f4')
AC = {'Am': 'A C E', 'F': 'F A C', 'Dm': 'D F A', 'E': 'E G# B', 'C': 'C E G', 'G': 'G B D', 'Em': 'E G B', 'Bb': 'Bb D F', 'A': 'A C# E', 'Gm': 'G Bb D', 'D': 'D F# A'}
def brano(accordi, voci, bat=.03, modo='barca', vb=.17, va=.035):
    A_ = accordi.split(); b = np.zeros(int(len(A_) * 6 * U * FS) + FS, 'f4')
    for i, a in enumerate(A_):
        T = i * 6 * U; r, q, w = AC[a].split()
        for k, n in ([(0, r), (3, w)] if modo == 'barca' else [(0, r), (2, r), (3, w), (5, r)] if modo == 'x' else [(0, r)]): L = int((.34 if modo != 'lento' else .9) * FS); metti(b, T + k * U, osc(hz(n + '2'), L, 't') * env(L, dec=.35 if modo != 'lento' else .8), vb)
        for k in range(6): n = (r, q, w, r, w, q)[k]; L = int(.15 * FS); metti(b, T + k * U, osc(hz(n + str(4 if k != 3 else 5)), L, 'p', .125) * env(L, dec=.12), va)
        if bat:
            for k in range(6): L = int((.05 if k % 3 else .03) * FS); metti(b, T + k * U, rum(L, 14000) * env(L, dec=.015), bat * (1 if k in (0, 3) else .5))
            L = int(.09 * FS); metti(b, T + 3 * U, rum(L, 6000) * env(L, dec=.03), bat * 1.4); L = int(.1 * FS); metti(b, T, osc(150, L, 't', f2=45) * env(L, dec=.06), bat * 6)
    for s, v, duty, forma in voci:
        t = 0
        for tok in s.replace('|', ' ').split():
            n, q = tok.split(':'); L = float(q) * U
            if n != '-': k = int(L * .92 * FS); metti(b, t, osc(hz(n), k, forma, duty, vib=.006) * env(k, dec=.45), v)
            t += L
    return b[:int(len(A_) * 6 * U * FS)]
TEMI = {
    'barca': lambda: brano('Am F Dm E Am F G C  F C Dm Am F Dm E Am', [('E5:2 C5:1 A4:2 C5:1|E5:2 F5:1 E5:2 D5:1|F5:2 E5:1 D5:2 F5:1|E5:5 -:1|C5:2 E5:1 A5:3|A5:2 G5:1 F5:3|G5:2 F5:1 E5:2 D5:1|E5:5 -:1|A5:2 C6:1 A5:3|G5:2 E5:1 C5:3|D5:2 F5:1 A5:3|E5:5 -:1|F5:2 E5:1 D5:2 C5:1|D5:2 E5:1 F5:3|E5:2 G#5:1 B5:3|A5:5 -:1', .085, .25, 'p')]),
    'passeggiata': lambda: brano('F Dm Gm C F Dm Gm C  Bb F Gm Dm Bb Gm C F', [('A4:1 C5:1 F5:1 A5:3|F5:1 D5:1 A4:1 F5:3|G5:1 Bb5:1 G5:1 D5:3|E5:3 G5:3|A5:2 G5:1 F5:3|D5:2 F5:1 A5:3|Bb5:2 A5:1 G5:3|C5:4 -:2|D5:2 F5:1 Bb5:3|A5:2 F5:1 C5:3|Bb4:2 D5:1 G5:3|F5:4 -:2|D5:1 Eb5:1 F5:1 Bb5:3|G5:1 F5:1 D5:1 Bb4:3|C5:2 E5:1 G5:3|F5:5 -:1', .08, .125, 'p')], modo='x', bat=.024),
    'vicoli': lambda: brano('Dm Dm A A A A Dm Dm  Gm Dm A Dm Gm Dm A Dm', [('D5:1 E5:1 F5:1 A5:2 F5:1|E5:1 F5:1 E5:1 D5:3|C#5:1 D5:1 E5:1 G5:2 E5:1|D5:1 E5:1 D5:1 C#5:3|A4:1 C#5:1 E5:1 A5:2 G5:1|F5:1 E5:1 D5:1 C#5:3|D5:1 F5:1 A5:1 F5:2 D5:1|D5:4 -:2|Bb5:2 A5:1 G5:2 F5:1|A5:2 G5:1 F5:2 E5:1|G5:2 F5:1 E5:2 C#5:1|F5:3 D5:3|Bb5:1 A5:1 G5:1 Bb5:3|A5:1 G5:1 F5:1 A5:3|E5:1 F5:1 G5:1 E5:1 C#5:2|D5:5 -:1', .075, .25, 'p')], modo='x', bat=.034),
    'antico': lambda: brano('Am G F E Am Dm E Am  F G C Am Dm Am E Am', [('A4:3 E5:3|D5:3 B4:3|C5:3 A4:3|B4:5 -:1|E5:3 A5:3|F5:3 D5:3|E5:2 D5:1 C5:2 B4:1|A4:5 -:1|A5:3 F5:3|G5:3 B5:3|C6:3 G5:3|E5:5 -:1|F5:2 E5:1 D5:3|E5:2 D5:1 C5:3|B4:2 C5:1 D5:2 B4:1|A4:5 -:1', .085, .5, 'p'), ('C4:3 C5:3|B3:3 G4:3|A3:3 F4:3|G#3:5 -:1', .04, .25, 'p')], modo='lento', bat=0, vb=.2),
    'finale': lambda: brano('C Am F G C Em F G', [('G4:2 C5:1 E5:2 G5:1|A5:2 G5:1 E5:3|F5:2 E5:1 D5:2 F5:1|G5:5 -:1|C6:2 B5:1 A5:2 G5:1|G5:2 E5:1 B4:3|A4:2 C5:1 F5:2 A5:1|G5:5 -:1', .09, .5, 'p')], bat=.03),
    'furtivo': lambda: brano('Am Am Dm Am E E Am Am', [('A4:1 -:1 C5:1 -:1 B4:1 A4:1|E5:1 -:2 Eb5:1 E5:2|D5:1 -:1 F5:1 -:1 E5:1 D5:1|C5:1 -:2 B4:1 C5:2|B4:1 -:1 D5:1 -:1 C5:1 B4:1|G#4:1 -:2 B4:1 E5:2|C5:1 B4:1 A4:1 E5:1 C5:1 A4:1|A4:4 -:2', .085, .125, 'p')], bat=.018, modo='barca'),
    'allegro': lambda: brano('C G Am F C G F C', [('E5:1 G5:1 C6:1 G5:2 E5:1|D5:1 G5:1 B5:1 G5:3|C5:1 E5:1 A5:1 E5:2 C5:1|F5:2 E5:1 D5:3|E5:1 G5:1 C6:1 G5:2 E5:1|D5:2 E5:1 G5:3|A5:2 G5:1 F5:2 D5:1|C5:5 -:1', .085, .25, 'p')], bat=.03, modo='x'),
    'tensione': lambda: brano('Am Bb Am E Am Bb Dm E', [('A4:1 A4:1 -:1 A4:1 Bb4:2|Bb4:1 Bb4:1 -:1 Bb4:1 D5:2|A4:1 A4:1 -:1 C5:1 E5:2|E5:3 G#5:3|A5:1 A5:1 -:1 A5:1 G5:2|F5:1 F5:1 -:1 D5:1 Bb4:2|D5:2 F5:1 A5:3|G#5:5 -:1', .08, .25, 'p')], bat=.034, modo='x'),
    'mistero': lambda: brano('Am F Dm E Am F G E', [('E5:3 C5:3|F5:3 A4:3|D5:3 F5:3|E5:5 -:1|A5:3 E5:3|C6:3 A5:3|B5:3 G5:3|G#5:5 -:1', .08, .5, 't')], bat=0, modo='lento', vb=.18),
}


def mescola_tutto(voce, FINE, inizio, EV, MUSICA, BRANI_MIEI={}, MUTI=(), EFFETTI_MIEI={}):
    N = int(FINE * FS); mus = np.zeros(N, 'f4'); sfx = np.zeros(N, 'f4')
    for nome, a, z in MUSICA:
        b = brano(**BRANI_MIEI[nome]) if nome in BRANI_MIEI else TEMI[nome](); a = inizio[a]; z = inizio[z] if z else FINE
        n = int((z - a) * FS); r = np.tile(b, n // len(b) + 1)[:n].copy(); k = min(int(.4 * FS), n // 4); r[:k // 5] *= np.linspace(0, 1, k // 5); r[-k:] *= np.linspace(1, 0, k); i = int(a * FS); r = r[:N - i]; mus[i:i + len(r)] += r
    for s, a, z in MUTI:
        i, j = int((inizio[s] + a) * FS), int((inizio[s] + z) * FS); r = int(.08 * FS); mus[i:i + r] *= np.linspace(1, .15, r); mus[i + r:j] *= .15; q = mus[j:j + r]; q *= np.linspace(.15, 1, r)[:len(q)]
    def P(t, f, L, v, duty=.5, f2=None, dec=None, forma='p'): n = int(L * FS); metti(sfx, t, osc(f, n, forma, duty, f2) * env(n, dec=dec, rel=.008), v)
    def Z(t, rate, L, v, dec): n = int(L * FS); metti(sfx, t, rum(n, rate) * env(n, .001, dec), v)
    for t, n, p in EV:
        if n in EFFETTI_MIEI: EFFETTI_MIEI[n](P, Z, t, p)
        else: effetto(sfx, P, Z, t, n, p)
    mus = resample_poly(mus, 1, O); sfx = resample_poly(sfx, 1, O); y = mescola(voce, mus, sfx, .30, .42, .55); k = int(.5 * SR); y[-k:] *= np.linspace(1, 0, k)
    v = np.pad(voce, (0, max(0, len(mus) - len(voce))))[:len(mus)]; p = np.convolve(np.abs(v), np.ones(4800) / 4800, 'same') > .01; db = lambda a: 20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-9)
    print('voce', round(db(v[p]), 1), 'dB | musica ed effetti mentre parla', round(db((mus * .3 * .45 + sfx * .42 * .65)[p]), 1), 'dB (almeno 12 sotto la voce)'); return y


def mescola(voce, mus, sfx, vm=.30, ve=.45, giu=.55):
    n = len(mus); voce = np.pad(voce, (0, max(0, n - len(voce))))[:n]
    e = sosfilt(butter(1, 2.2, fs=SR, output='sos'), np.abs(voce)); d = np.clip(e / .035, 0, 1)   # musica giu' mentre si parla
    x = voce * 1.0 + mus * vm * (1 - giu * d) + sfx * ve * (1 - .35 * d); x = np.tanh(x * 1.25) / 1.25; return x / max(1, abs(x).max() / .95)


def effetto(sfx, P, Z, t, n, p):
    if n == 'boom': P(t, 130, .5, .45, forma='t', f2=38, dec=.2); Z(t, 2500, .35, .10, .1)
    elif n == 'ascensore': P(t, 90, 1.5, .10, forma='t', f2=150); [P(t + i * .12, 700, .02, .03, .25) for i in range(12)]; P(t + 1.55, 1175, .12, .06, .5, dec=.1); P(t + 1.7, 880, .3, .06, .5, dec=.15)
    elif n == 'caduta': P(t, 1300, .42, .05, .25, f2=240)
    elif n == 'splat': P(t, 160, .3, .45, forma='t', f2=40, dec=.12); Z(t, 3500, .3, .18, .08)
    elif n == 'gorgo':
        for i in range(15): f = 330 * .93 ** i; P(t + i * .105, f, .07, .07, .5, f2=f * 1.7)
    elif n == 'gorgo2': P(t, 90, .9, .22, forma='t', f2=140); Z(t, 900, .8, .05, .4)
    elif n == 'gameover':
        for i, q in enumerate(('E5', 'B4', 'G4', 'E4')): P(t + i * .15, hz(q), .14, .11, .5)
        P(t + .6, hz('Eb4'), .42, .11, .5, f2=hz('B3'))
    elif n == 'toc': P(t, 210, .12, .5, forma='t', f2=60, dec=.05); Z(t, 5200, .07, .2, .02); P(t, 340 + p * 14, .05, .08, .5, dec=.03)
    elif n == 'moneta': P(t + .05, 988 * 2 ** (p % 8 / 12), .05, .05, .5); P(t + .1, 1319 * 2 ** (p % 8 / 12), .13, .05, .5, dec=.08)
    elif n == 'pianta': P(t, 262 * 2 ** ([0, 2, 4, 5, 7, 9, 11, 12, 16][p % 9] / 12), .11, .08, .5, dec=.07); P(t, 180, .08, .3, forma='t', f2=70, dec=.04); Z(t, 5000, .03, .08, .01)
    elif n == 'sale': P(t, 330 * 2 ** (p / 12), .07, .045, .25)
    elif n == 'premio': [P(t + i * .065, hz(q), .07 if i < 3 else .32, .08, .5, dec=None if i < 3 else .2) for i, q in enumerate(('C5', 'E5', 'G5', 'C6'))]
    elif n == 'masso': P(t, 170, .35, .5, forma='t', f2=36, dec=.13); Z(t, 2600, .2, .18, .06)
    elif n == 'sasso': P(t, 500 + p % 12 * 22, .05, .07, .5, dec=.03); Z(t, 4200, .06, .12, .02); P(t, 150, .08, .25, forma='t', f2=60, dec=.04)
    elif n == 'morso': [(Z(t + i * .07, 2200, .045, .14, .02), P(t + i * .07, 240, .04, .08, .25, f2=130)) for i in range(2)]
    elif n == 'ossigeno': P(t, 880 * 2 ** (-p / 9), .09, .07, .25)
    elif n == 'spento': P(t, 420, .7, .08, .5, f2=60); P(t, 200, .7, .2, forma='t', f2=40)
    elif n == 'indietro': P(t, 1200 if p % 2 else 900, .025, .045, .25)
    elif n == 'errore': P(t, 160, .16, .10, .5); P(t + .2, 120, .3, .10, .5)
    elif n == 'scossa': Z(t, 260, .7, .35, .3); P(t, 60, .7, .4, forma='t', f2=40, dec=.4)
    elif n in ('goccia', 'splash'): P(t, 600 + p % 5 * 90, .07, .07, .5, f2=1300 + p % 5 * 100); Z(t, 3000, .12, .10, .05) if n == 'splash' else None
    elif n == 'sega': Z(t, 1800, .16, .07, .1); Z(t + .18, 1300, .14, .06, .1)
    elif n == 'urlo': P(t, 500, .5, .10, .5, f2=1300); 
    elif n == 'salto': P(t, 300, .09, .05, .5, f2=620)
    elif n == 'sirena':
        k = int(3.4 * FS); tt = np.arange(k) / FS; f = 420 + 200 * np.sin(2 * np.pi * tt / 1.7 - 1.57); ph = np.cumsum(f) / FS % 1; metti(sfx, t, np.where(ph < .5, 1., -1.) * env(k, .3, None, .8), .035)
    elif n == 'fuoco': Z(t, 1500, 2.6, .05, 1.5)
    elif n == 'blip2': P(t, 660 + p % 3 * 110, .05, .045, .25)
    elif n == 'passo': Z(t, 3800, .03, .05, .012); P(t, 170 + p % 2 * 40, .03, .06, forma='t', f2=90)
    elif n == 'zip': P(t, 260, .28, .06, .25, f2=1500)
    elif n == 'pop': P(t, 380, .08, .10, .5, f2=900, dec=.05)
    elif n == 'click': P(t, 1800, .018, .05, .25); Z(t, 8000, .02, .05, .008)
    elif n == 'vento': Z(t, 700, 1.2, .05, .6)
    else: raise SystemExit(f'effetto sconosciuto: {n}')
