"""Voce italiana (Gemini TTS via Zapier) -> tempi di ogni frase.
1) python3 kit/voce.py episodi/ID --testo            controlla i testi e scrive _lavoro/parte0.txt, parte1.txt... da far leggere
2) python3 kit/voce.py episodi/ID audio0.wav [audio1.wav ...]   un audio per parte: controlla che dica il testo, scrive _lavoro/voce.wav e tempi.json
Serve: pip install --break-system-packages faster-whisper soundfile scipy pillow numpy"""
import os,re,sys,json,hashlib,subprocess,tempfile,difflib
os.environ['EP8']=sys.argv[1]
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
from formato import *
D=os.path.expanduser('~/.whisper-small');PK='@skillninja/shortmovie-telop-model-p'
SHA='ca732cb1379efc49417d028465f543d83a39de2c61f3027678de103dc404ce73'
def scarica():
    if os.path.exists(D+'/ok'): return
    os.makedirs(D,exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        b=b''
        for i in range(4):
            os.makedirs(f'{t}/{i}');subprocess.run(f'npm pack {PK}{i}@1.0.0 --silent && tar xzf *.tgz',shell=True,check=True,cwd=f'{t}/{i}',stdout=subprocess.DEVNULL)
            b+=open(f'{t}/{i}/package/model.bin.part{i}','rb').read()
        assert hashlib.sha256(b).hexdigest()==SHA,'modello di controllo alterato'
        open(D+'/model.bin','wb').write(b)
        for n in ('config','tokenizer','vocabulary','preprocessor_config'): open(f'{D}/{n}.json','wb').write(open(f'{t}/0/package/{n}.json','rb').read())
    open(D+'/ok','w').close()
NUM={'quaranta':'40','trentacinque':'35'}
def parole(s): return [NUM.get(w,w) for w in re.sub(r'[^\w]+',' ',s.lower()).split()]
_m=None
def ascolta(x,sr,modo=0):
    """parole sentite, con i tempi. A volte il riconoscimento salta un pezzo: per questo ci sono 3 modi"""
    global _m
    from faster_whisper import WhisperModel
    _m=_m or WhisperModel(D,device='cpu',compute_type='int8',local_files_only=True); y=resample_poly(x,16000,sr).astype('f4'); H=[]
    if modo<2: pezzi=[(0,len(y))]
    else:   # spezza nei silenzi, circa ogni 12 secondi
        e=np.convolve(np.abs(y),np.ones(1600)/1600,'same'); c=[0]
        while len(y)-c[-1]>20*16000: a=c[-1]+9*16000; c.append(a+int(np.argmin(e[a:a+7*16000])))
        pezzi=list(zip(c,c[1:]+[len(y)]))
    for a,b in pezzi:
        s,_=_m.transcribe(y[a:b],language='it',beam_size=5,word_timestamps=True,condition_on_previous_text=modo==0)
        H+=[(p,w.start+a/16000,w.end+a/16000) for q in s for w in q.words for p in parole(w.word)]
    return H
def segmenti(audio, F, soglia=.88):
    x, sr = sf.read(audio); x = x if x.ndim == 1 else x.mean(1); x = x / abs(x).max() * .85
    A = [(p, k) for k, f in enumerate(F) for p in parole(f)]; a = [p for p, _ in A]; M = None
    for modo in range(3):
        H_ = ascolta(x, sr, modo); M_ = difflib.SequenceMatcher(None, a, [p for p, _, _ in H_], autojunk=False); print(f'corrispondenza {M_.ratio():.0%} (modo {modo})')
        if M is None or M_.ratio() > M.ratio(): M, H = M_, H_
        if M.ratio() > .94: break
    h = [p for p, _, _ in H]
    for op, i, j, k, l in M.get_opcodes():
        if op != 'equal': print('  diverso:', ' '.join(a[i:j]) or '-', '->', ' '.join(h[k:l]) or '-')
    assert M.ratio() > soglia
    ini = [None] * len(F); fin = [None] * len(F)
    for i, j, n in M.get_matching_blocks():
        for q in range(n):
            k = A[i + q][1]; _, s, e = H[j + q]; ini[k] = s if ini[k] is None else ini[k]; fin[k] = e
    for op, i, j, k, l in M.get_opcodes():   # parole capite male: usa comunque i loro tempi
        if op == 'replace':
            for q in range(i, j):
                z = A[q][1]; w = H[min(l - 1, k + (q - i) * (l - k) // (j - i))]
                if ini[z] is None or w[1] < ini[z]: ini[z] = w[1]
                if fin[z] is None or w[2] > fin[z]: fin[z] = w[2]
    assert None not in ini, [F[k] for k in range(len(F)) if ini[k] is None]
    n = int(.01 * sr); E = np.sqrt(np.convolve(x ** 2, np.ones(n) / n, 'same')); sil = E < .012; B = []
    for k in range(len(F) - 1):
        lo = int(max(ini[k], min(fin[k], ini[k + 1]) - .35) * sr); hi = int(min(fin[k + 1], max(fin[k], ini[k + 1]) + .35) * sr); best = None; p = lo
        while p < hi:
            if sil[p]:
                q = p
                while q < min(len(x), hi + sr) and sil[q]: q += 1
                if best is None or q - p > best[1] - best[0]: best = (p, q)
                p = q
            p += 1
        if best is None or best[1] - best[0] < .02 * sr: c = lo + int(np.argmin(E[lo:hi])); best = (c, c)
        B.append(best)
    on = np.where(~sil)[0]
    S = [(on[0] if k == 0 else B[k - 1][1], on[-1] if k == len(F) - 1 else B[k][0]) for k in range(len(F))]
    m = int(.03 * sr); return x, sr, [(max(0, a - m), min(len(x), b + m)) for a, b in S]

SR = 48000
def voce_pulita(v, sr):
    v = resample_poly(v, SR, sr); v = sosfilt(butter(2, 85, 'hp', fs=SR, output='sos'), v)
    e = np.sqrt(sosfilt(butter(1, 12, fs=SR, output='sos'), v ** 2).clip(1e-9)); g = np.where(e > .12, (.12 / e) ** .45, 1.); return v * g

def parti():
    """divide le scene in parti da leggere: una sola per gli Short, al massimo 2.500 caratteri l'una per i video lunghi"""
    if not LUNGO: return [SCENE]
    if TESTO.get('parti'):   # facoltativo in testo.json: id della prima scena di ogni parte
        q=[[s[0] for s in SCENE].index(x) for x in TESTO['parti']]; return [SCENE[a:b] for a,b in zip(q,q[1:]+[len(SCENE)])]
    o=[[]]; n=0
    for s in SCENE:
        k=sum(map(len,s[1]))
        if n+k>2500 and o[-1]: o.append([]); n=0
        o[-1].append(s); n+=k
    return o
def testo():
    ok=True; par=car=0; ids=[s[0] for s in SCENE]; assert len(set(ids))==len(ids),'id di scena ripetuti'
    for s,F,p in SCENE:
        for f in F:
            q=righe(f); par+=len(f.split()); car+=len(f)
            if len(q)>RIGHE or max(map(len,q))>COL: ok=False; print('TROPPO LUNGA per il riquadro:',s,q)
            if re.search(r'\d',f): ok=False; print('numero da scrivere in lettere:',s,f)
    P=parti()
    for k,x in enumerate(P): open(f'{LAV}/parte{k}.txt','w',encoding='utf-8').write('\n\n'.join(' '.join(F) for _,F,_ in x))
    print('parole',par,'| scene',len(SCENE),'| durata stimata',round(car/14.5+sum(.45+p for _,_,p in SCENE)),'s | parti da leggere',len(P),[len(open(f'{LAV}/parte{k}.txt').read()) for k in range(len(P))]); assert ok,'testi da correggere'
def tempi(audio):
    P=parti(); assert len(audio)==len(P),f'servono {len(P)} audio, uno per parte'; scarica(); out=[]; pezzi=[]; t=.35
    for w,p in zip(audio,P):
        F=[f for _,fs,_ in p for f in fs]; x,sr,S=segmenti(w,F,.85); v=voce_pulita(x,sr); r=SR/sr; v=v*(.12/np.sqrt((v[np.abs(v)>.02]**2).mean())); i=0
        for s,fs,pausa in p:
            sc=dict(id=s,start=t if out else 0,frasi=[]); t+=.18 if out else 0
            for j,f in enumerate(fs):
                a,b=S[i]; q=v[int(a*r):int(b*r)].copy(); m=int(.012*SR); q[:m]*=np.linspace(0,1,m); q[-m:]*=np.linspace(1,0,m); pezzi.append((t,q)); d=len(q)/SR; sc['frasi'].append([f,round(t,3),round(t+d,3)]); t+=d
                if j<len(fs)-1: t+=min(.5 if LUNGO else .36,max(.16,(S[i+1][0]-b)/sr))
                i+=1
            t+=(.42 if LUNGO else .26)+pausa; sc['end']=t; out.append(sc)
    N=int(t*SR); V=np.zeros(N)
    for a,q in pezzi: k=int(a*SR); V[k:k+len(q)]+=q[:N-k]
    sf.write(LAV+'/voce.wav',V.astype('f4'),SR); json.dump(out,open(LAV+'/tempi.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(f'durata {int(t//60)}:{t%60:04.1f}'); print(' | '.join(f"{s['id']} {s['start']:.1f} ({s['end']-s['start']:.1f})" for s in out))
if __name__=='__main__': testo() if sys.argv[2:]==['--testo'] else tempi(sys.argv[2:])
