"""python3 kit/monta.py episodi/ID [--prova]   voce -> scene -> sonoro -> episodi/ID/_lavoro/finale.mp4"""
import sys,os,json,subprocess,urllib.request
from multiprocessing import Pool
EP=os.path.abspath(sys.argv[1]);os.environ['EPISODIO']=EP;L=EP+'/_lavoro';os.makedirs(L,exist_ok=True)
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),EP]
import numpy as np,soundfile as sf
def voce():
    from kokoro_onnx import Kokoro
    D=os.path.expanduser('~/.kokoro');os.makedirs(D,exist_ok=True)
    for n in ('kokoro-v1.0.onnx','voices-v1.0.bin'):
        if not os.path.exists(f'{D}/{n}'):
            subprocess.run(['curl','-fsSL','-o',f'{D}/{n}.tmp','https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'+n],check=True);os.rename(f'{D}/{n}.tmp',f'{D}/{n}')
    k=Kokoro(D+'/kokoro-v1.0.onnx',D+'/voices-v1.0.bin');S=json.load(open(EP+'/testo.json'))['frasi'];SR=24000;t=.15;out=[np.zeros(int(.15*SR))];tm=[]
    for s in S:
        sc=dict(start=t if tm else 0,frasi=[])
        for f in s:
            a,_=k.create(f,voice='if_sara',speed=1.06,lang='it');a=np.trim_zeros(np.where(abs(a)<.004,0,a));sc['frasi'].append([f,t,t+len(a)/SR]);out+=[a,np.zeros(int(.22*SR))];t+=len(a)/SR+.22
        out.append(np.zeros(int(.2*SR)));t+=.2;sc['end']=t;tm.append(sc)
    tm[-1]['end']+=.5;out.append(np.zeros(int(.5*SR)));a=np.concatenate(out);sf.write(L+'/voce.wav',a/abs(a).max()*.85,SR);json.dump(tm,open(L+'/tempi.json','w'),ensure_ascii=False,indent=1)
    for s in tm: print(f"{s['start']:.2f}-{s['end']:.2f}",[f[0] for f in s['frasi']])
def suono(T,FX):
    from scipy.signal import resample_poly,butter,sosfilt
    SR=48000;v,_=sf.read(L+'/voce.wav');v=resample_poly(v,2,1);N=round(T[-1]['end']*SR);v=np.pad(v,(0,max(0,N-len(v))))[:N];t=np.arange(N)/SR;m=np.zeros(N)
    seme=sum(map(ord,os.path.basename(EP)));tr=2**([0,2,-2,3,-3,5][seme%6]/12);pat=[[4,3,2,3,4,2,3,2],[2,3,4,3,2,4,3,4],[4,2,3,4,2,3,4,3]][seme%3];Q=4.2
    ch=np.array([[110,164.8,220,277.2],[92.5,138.6,185,220],[73.4,146.8,185,220],[82.4,123.5,164.8,207.7]])*tr
    for k in range(int(N/SR/Q)+1):
        a=t-k*Q;e=np.clip(a/1.2,0,1)*np.clip((Q+1.2-a)/1.2,0,1)*(a>0)
        for f in ch[k%4]: m+=e*(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.003*t))*.018
        for j,f in enumerate(pat): b=a-j*Q/8;m+=(b>0)*np.exp(-np.clip(b,0,9)*7)*np.sin(2*np.pi*ch[k%4][f%4]*4*b)*.022
    for e in FX:
        a=t-e[1]
        if e[0]=='plop': m+=e[2]*(a>0)*np.exp(-np.clip(a,0,9)*16)*np.sin(2*np.pi*(260*a+3600*np.clip(a,0,.12)**2))
        else: m+=e[2]*(a>0)*np.exp(-np.clip(a,0,9)*6)*(np.sin(2*np.pi*e[3]*a)+.4*np.sin(2*np.pi*e[3]*2.76*a))
    d=1-.45*np.clip(sosfilt(butter(1,3,fs=SR,output='sos'),abs(v))/.08,0,1);x=v*.95+m*d;x[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR));sf.write(L+'/mix.wav',np.stack([x,x],1)/max(1,abs(x).max()/.95),SR)
if __name__=='__main__':
    if not os.path.exists(L+'/tempi.json') or os.path.getmtime(L+'/tempi.json')<os.path.getmtime(EP+'/testo.json'): voce()
import base,scene
W,H,FPS,C=base.W,base.H,base.FPS,base.C;T=base.T
def frame(i,t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);base.bg(c);scene.SC[i](c,t-T[i]['start'],t,T[i]);base.sotto(c,t,T[i]);return s
def render(i):
    a,b=round(T[i]['start']*FPS),round(T[i]['end']*FPS);tmp=f'{L}/_s{i}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-threads','1',tmp],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(bytes(frame(i,n/FPS).get_data()))
    p.stdin.close();assert p.wait()==0;os.rename(tmp,f'{L}/s{i}.mp4')
if __name__=='__main__':
    assert len(scene.SC)==len(T),'una funzione per scena'
    if '--prova' in sys.argv:
        from PIL import Image
        P=[(i,s['start']+(s['end']-s['start'])*q) for i,s in enumerate(T) for q in (.05,.45,.9)];n=6;r=-(-len(P)//n);o=Image.new('RGB',(n*330,r*587))
        for k,(i,t) in enumerate(P): o.paste(Image.frombuffer('RGB',(W,H),bytes(frame(i,t).get_data()),'raw','BGRX').resize((330,587)),(k%n*330,k//n*587))
        o.save(L+'/prova.png');print('guarda',L+'/prova.png');sys.exit()
    suono(T,scene.FX)
    with Pool(2) as p: p.map(render,range(len(T)),1)
    open(L+'/l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(len(T))))
    subprocess.run(f"ffmpeg -v error -y -f concat -safe 0 -i {L}/l.txt -i {L}/mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart {L}/finale.mp4",shell=True,check=True);print('ok',L+'/finale.mp4',os.path.getsize(L+'/finale.mp4')//1024,'KB')
