"""python3 kit/voce.py AUDIO.wav episodi/ID [episodi/ID2]
Prende la lettura generata da Gemini TTS (un solo audio, anche per 2 episodi di fila), controlla che dica davvero il testo,
trova i tempi di ogni frase, accorcia le pause troppo lunghe e scrive _lavoro/voce.wav e _lavoro/tempi.json.
Serve: pip install --break-system-packages faster-whisper soundfile scipy"""
import os,re,sys,json,hashlib,subprocess,tempfile,difflib,unicodedata,numpy as np,soundfile as sf
D=os.path.expanduser('~/.whisper-small');PK='@skillninja/shortmovie-telop-model-p'
SHA='ca732cb1379efc49417d028465f543d83a39de2c61f3027678de103dc404ce73'
DENTRO,TRA=.34,.46   # pausa massima tra frasi della stessa scena / tra scene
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
def ascolta(x,sr):
    from scipy.signal import resample_poly
    from faster_whisper import WhisperModel
    m=WhisperModel(D,device='cpu',compute_type='int8',local_files_only=True);s,_=m.transcribe(resample_poly(x,16000,sr).astype('f4'),language='it',beam_size=5,word_timestamps=True)
    return [(p,w.start,w.end) for q in s for w in q.words for p in parole(w.word)]
def main(audio,EPS):
    scarica();x,sr=sf.read(audio);x=x if x.ndim==1 else x.mean(1);x=x/abs(x).max()*.85
    F=[(e,i,j,f) for e in EPS for i,s in enumerate(json.load(open(e+'/testo.json'))['frasi']) for j,f in enumerate(s)]
    H=ascolta(x,sr);A=[(p,k) for k,q in enumerate(F) for p in parole(q[3])];a=[p for p,_ in A];h=[p for p,_,_ in H]
    M=difflib.SequenceMatcher(None,a,h,autojunk=False);r=M.ratio();print(f'corrispondenza testo/audio: {r:.0%}')
    for op,i,j,k,l in M.get_opcodes():
        if op!='equal': print('  diverso:',' '.join(a[i:j]) or '-','->',' '.join(h[k:l]) or '-')
    assert r>.90,'l\'audio non dice il testo: rigenerare'
    ini=[None]*len(F);fin=[None]*len(F)
    for i,j,n in M.get_matching_blocks():
        for q in range(n):
            k=A[i+q][1];_,s,e=H[j+q];ini[k]=s if ini[k] is None else ini[k];fin[k]=e
    assert None not in ini,'frase non trovata nell\'audio'
    n=int(.01*sr);E=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'));sil=E<.012
    # confine tra frasi: il silenzio piu lungo vicino al passaggio
    B=[]
    for k in range(len(F)-1):
        lo=int(max(ini[k],min(fin[k],ini[k+1])-.35)*sr);hi=int(min(fin[k+1],max(fin[k],ini[k+1])+.35)*sr);best=None;p=lo
        while p<hi:
            if sil[p]:
                q=p
                while q<min(len(x),hi+sr) and sil[q]: q+=1
                if best is None or q-p>best[1]-best[0]: best=(p,q)
                p=q
            p+=1
        if best is None or best[1]-best[0]<.02*sr: c=lo+int(np.argmin(E[lo:hi]));best=(c,c)
        B.append(best)
    on=np.where(~sil)[0];S=[(on[0] if k==0 else B[k-1][1],on[-1] if k==len(F)-1 else B[k][0]) for k in range(len(F))]
    for e in EPS:
        out=[np.zeros(int(.12*sr))];t=.12;tm=[];K=[k for k,q in enumerate(F) if q[0]==e]
        for k in K:
            _,i,j,f=F[k];s0,s1=S[k];m=int(.03*sr);seg=x[max(0,s0):s1];last=k==K[-1];nuova=not last and F[k+1][1]!=i
            if j==0: tm.append(dict(start=t if tm else 0,frasi=[]))
            tm[-1]['frasi'].append([f,t,t+len(seg)/sr]);out.append(seg);t+=len(seg)/sr
            if last: g=.7;pz=np.zeros(int(g*sr));c=x[s1:s1+int(.12*sr)];pz[:len(c)]=c*np.linspace(1,0,len(c)) if len(c) else 0
            else:
                nat=x[B[k][0]:B[k][1]];mx=int((TRA if nuova else DENTRO)*sr)
                if len(nat)>mx: h2=mx//2;nat=np.r_[nat[:h2],nat[-(mx-h2):]]
                if e!=F[k+1][0]: nat=nat[:0]
                pz=nat
            out.append(pz);t+=len(pz)/sr;tm[-1]['end']=t-(.05 if nuova and len(pz)>.1*sr else 0)
        for u,v in zip(tm,tm[1:]): v['start']=u['end']
        L=e+'/_lavoro';os.makedirs(L,exist_ok=True);sf.write(L+'/voce.wav',np.concatenate(out),sr);json.dump(tm,open(L+'/tempi.json','w'),ensure_ascii=False,indent=1)
        print(os.path.basename(e),f'{t:.1f} s')
        for s in tm: print(f"  {s['start']:.2f}-{s['end']:.2f}",[(f,round(p,2),round(q,2)) for f,p,q in s['frasi']])
if __name__=='__main__': main(sys.argv[1],[os.path.abspath(e) for e in sys.argv[2:]])
