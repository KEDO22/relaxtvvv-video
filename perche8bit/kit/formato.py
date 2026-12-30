"""Legge quale episodio si sta facendo (variabile EP8) e il suo formato."""
import os, sys, json
K = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(K)
EP = os.path.abspath(os.environ['EP8']); LAV = EP + '/_lavoro'; os.makedirs(LAV, exist_ok=True)
SCHEDA = json.load(open(EP + '/scheda.json', encoding='utf-8')); assert SCHEDA['formato'] in ('corto', 'lungo')
LUNGO = SCHEDA['formato'] == 'lungo'; W, H = (320, 180) if LUNGO else (180, 320)
COL = 36 if LUNGO else 18; RIGHE = 3 if LUNGO else 4          # caratteri per riga e righe massime del riquadro
TESTO = json.load(open(EP + '/testo.json', encoding='utf-8')); SCENE = TESTO['scene']      # [[id, [frasi], pausa dopo], ...]
def righe(f, w=COL):
    o = ['']
    for p in f.split():
        if len(o[-1]) + len(p) + (o[-1] != '') > w: o.append('')
        o[-1] += (' ' if o[-1] else '') + p
    return o
