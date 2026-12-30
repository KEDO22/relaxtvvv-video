"""Disegna, prova e monta un episodio.
python3 kit/motore.py episodi/ID prova [z] [id:0.2,0.6 ...]   foglio di fotogrammi in _lavoro/prova.png (z = ingrandimento, 2-3)
python3 kit/motore.py episodi/ID controlla                     disegna tutto il video a campione e segnala errori
python3 kit/motore.py episodi/ID monta [id ...]                video finito in _lavoro/finale.mp4 (con id: ridisegna solo quelle scene)
python3 kit/motore.py episodi/ID foto                          foglio di fotogrammi presi dal video finito, in _lavoro/foto.png"""
import os, sys, json, subprocess, time
os.environ['EP8'] = sys.argv[1]
from base import *
import base; sys.path.insert(0, EP)
import scene
for s in TEMPI: assert hasattr(scene, s), f'manca la funzione della scena {s}'
B = [round(s['start'] * 30) for s in TL] + [round(FINE * 30)]
_yy, _xx = np.mgrid[0:H, 0:W]; SOGLIA = BAYER[(_yy // 10) % 4, (_xx // 10) % 4]
def disegna(g, s):
    im = Image.new('RGB', (W, H)); F, L = fr(s['id']); getattr(scene, s['id'])(im, ImageDraw.Draw(im), g - s['start'], L, F)
    if s['id'] not in getattr(scene, 'SENZA_RIQUADRO', ()): dialogo(ImageDraw.Draw(im), g, s['frasi'])
    return im
def fotogramma(n, i):
    s = TL[i]; im = disegna(max(s['start'], n / 30), s); u = (n - B[i]) / 30
    if i and u < .2: v = disegna(s['start'] - 1 / 30, TL[i - 1]); m = SOGLIA > u / .2; x = np.asarray(im).copy(); x[m] = np.asarray(v)[m]; im = Image.fromarray(x)
    return im
def foglio(L, z, n, f):
    r = -(-len(L) // n); o = Image.new('RGB', (n * (W * z + 6), r * (H * z + 16)), (60, 0, 60)); d = ImageDraw.Draw(o)
    for k, (nome, im) in enumerate(L): x, y = k % n * (W * z + 6), k // n * (H * z + 16); o.paste(im.resize((W * z, H * z), 0), (x, y + 12)); d.text((x + 2, y + 1), nome, fill=(255, 255, 0))
    o.save(f); print(f, o.size)
def prova(a):
    z = int(a.pop(0)) if a and a[0].isdigit() else 2; L = []
    for q in a or [s['id'] for s in TL]:
        i, _, fz = q.partition(':'); s = TEMPI[i]; T = s['end'] - s['start']
        for f in ([float(x) for x in fz.split(',')] if fz else (.25, .8)): L.append((f'{i} {f:.2f} ({T * f:.1f}s)', disegna(s['start'] + T * f, s)))
    foglio(L, z, (3 if LUNGO else 6) if z == 2 else (2 if LUNGO else 4), LAV + '/prova.png')
def _ctrl(i):
    R = []
    for n in range(B[i], B[i + 1], 4):
        try: fotogramma(n, i)
        except Exception as e: R.append((TL[i]['id'], round(n / 30 - TL[i]['start'], 2), repr(e))); break
    return R
V = f"scale={W * 6}:{H * 6}:flags=neighbor:out_color_matrix=bt709:out_range=tv,format=yuv420p"
COL_ = '-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv'.split()
def _scena(i):
    f = f'{LAV}/s{i:03d}.mp4'
    if os.path.exists(f): return
    t = f'{LAV}/_s{i:03d}.mp4'; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', V, '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', *COL_, '-threads', '1', t], stdin=subprocess.PIPE)
    for n in range(B[i], B[i + 1]): p.stdin.write(fotogramma(n, i).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.rename(t, f)
def monta(solo):
    from multiprocessing import Pool
    import soundfile as sf, suono
    assert base.VERI, 'manca la voce: prima kit/voce.py'; t0 = time.time(); firma = LAV + '/firma.txt'; ora = str((B, max(os.path.getmtime(f'{EP}/{f}') for f in os.listdir(EP) if f.endswith('.py'))))
    if not solo and (not os.path.exists(firma) or open(firma).read() != ora): solo = [s['id'] for s in TL]
    for i, s in enumerate(TL):
        if (s['id'] in solo or i and TL[i - 1]['id'] in solo) and os.path.exists(f'{LAV}/s{i:03d}.mp4'): os.remove(f'{LAV}/s{i:03d}.mp4')
    open(firma, 'w').write(ora)   # se il montaggio si interrompe, rilanciandolo riparte da dove era arrivato
    v, _ = sf.read(LAV + '/voce.wav'); g = lambda k, x: getattr(scene, k, x)
    y = suono.mescola_tutto(v, FINE, {k: s['start'] for k, s in TEMPI.items()}, EV, g('MUSICA', [('allegro', TL[0]['id'], None)]), g('BRANI_MIEI', {}), g('MUTI', ()), g('EFFETTI_MIEI', {})); sf.write(LAV + '/mix.wav', np.stack([y, y], 1).astype('f4'), 48000)
    with Pool(2) as p: p.map(_scena, range(len(TL)), 1)
    open(LAV + '/l.txt', 'w').write(''.join(f"file 's{i:03d}.mp4'\n" for i in range(len(TL)))); fin = LAV + '/finale.mp4'
    A = ['-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart']
    base_ = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', LAV + '/l.txt']
    subprocess.run([*base_, '-i', LAV + '/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', *A, fin], check=True); mx = (40 if LUNGO else 12) * 2 ** 20
    if os.path.getsize(fin) > mx:   # troppo pesante per la pubblicazione: seconda codifica a peso fisso
        br = str(int((mx * .92 * 8) / FINE - 160000)); print('troppo pesante, ricodifico a', br)
        for q in ('1', '2'): subprocess.run([*base_, *([] if q == '1' else ['-i', LAV + '/mix.wav', '-map', '0:v', '-map', '1:a']), '-c:v', 'libx264', '-b:v', br, '-preset', 'medium', '-pass', q, '-passlogfile', LAV + '/2p', '-pix_fmt', 'yuv420p', *COL_, *(['-an', '-f', 'null', '/dev/null'] if q == '1' else [*A, fin])], check=True)
    if LUNGO: assert hasattr(scene, 'miniatura'), 'manca miniatura() in scene.py'; m = scene.miniatura(); assert m.size == (320, 180); m.resize((1280, 720), 0).save(LAV + '/miniatura.png')
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', fin, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[-1]
    print('fatto in', round(time.time() - t0), 's |', round(FINE, 1), 's |', round(os.path.getsize(fin) / 2 ** 20, 1), 'MB |', ' '.join(x.strip() for x in r.split('\n') if 'I:' in x or 'Peak:' in x))
def foto():
    n = 18 if not LUNGO else 24; L = []
    for k in range(n):
        t = FINE * (k + .5) / n; q = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', LAV + '/finale.mp4', '-frames:v', '1', '-vf', f'scale={W * 2}:{H * 2}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout; L.append((f'{t:.1f}s', Image.frombytes('RGB', (W * 2, H * 2), q)))
    z = 2; c = 6 if not LUNGO else 4; r = -(-n // c); o = Image.new('RGB', (c * (W * z + 6), r * (H * z + 16)), (60, 0, 60)); d = ImageDraw.Draw(o)
    for k, (s, im) in enumerate(L): x, y = k % c * (W * z + 6), k // c * (H * z + 16); o.paste(im, (x, y + 12)); d.text((x + 2, y + 1), s, fill=(255, 255, 0))
    o.save(LAV + '/foto.png'); print(LAV + '/foto.png', o.size)
if __name__ == '__main__':
    c, a = sys.argv[2], sys.argv[3:]
    if c == 'prova': prova(a)
    elif c == 'controlla':
        from multiprocessing import Pool
        with Pool(2) as p: R = [x for r in p.map(_ctrl, range(len(TL)), 1) for x in r]
        print('errori:', R or 'nessuno'); sys.exit(bool(R))
    elif c == 'monta': monta(a)
    elif c == 'foto': foto()
