"""Voce italiana: Supertonic 3 (licenza OpenRAIL-M, uso commerciale ammesso). Il modello si scarica una volta da npm e viene verificato."""
import os,re,json,base64,hashlib,subprocess,tempfile,numpy as np
D=os.path.expanduser('~/.supertonic');SR=44100
VOCE=2          # 0-4 femminili, 5-9 maschili
VEL=1.05;PASSI=16
SHA={
 "duration_predictor.onnx": "c3eb91414d5ff8a7a239b7fe9e34e7e2bf8a8140d8375ffb14718b1c639325db",
 "text_encoder.onnx": "c7befd5ea8c3119769e8a6c1486c4edc6a3bc8365c67621c881bbb774b9902ff",
 "tts.json": "42078d3aef1cd43ab43021f3c54f47d2d75ceb4e75f627f118890128b06a0d09",
 "unicode_indexer.bin": "8402ca48e5189a8950138580b0fff64db6f072f24ac07cd54ba8b2fbb9883b30",
 "vector_estimator.onnx": "20cd86fa5c6effedfda0e7cffe5b0569ca401c440a0c3a1d72bf39286c0db3fd",
 "vocoder.onnx": "e923d60f53f95eb1ce235f1dc33ec56d9c057823c96fa6f8acf98f32b0da6152",
 "voice.bin": "67d5209b0ee8ce6c74105ffbe12fe6a7628aea3b4ba2fcb308a4a67938a93ce8"
}
def scarica():
    if all(os.path.exists(f'{D}/{n}') for n in SHA): return
    os.makedirs(D,exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        for k in ('','-2','-3'):
            os.makedirs(f'{t}/p{k}');subprocess.run(f'npm pack @3sln/donki-lle-voice-multi{k}@0.1.1 --silent && tar xzf *.tgz',shell=True,check=True,cwd=f'{t}/p{k}',stdout=subprocess.DEVNULL)
        v=open(t+'/p/package/voice.js').read();v=json.loads(v[v.index('{'):v.rindex('}')+1])
        for n in SHA:
            b=b''
            for p in v['files'][n]['parts']:
                k,r=re.fullmatch(r'@3sln/donki-lle-voice-multi(-\d)?@0\.1\.1/(c/\d+\.js)',p).groups();b+=base64.b64decode(re.search(r'"([A-Za-z0-9+/=]+)"',open(f'{t}/p{k or ""}/package/{r}').read())[1])
            assert hashlib.sha256(b).hexdigest()==SHA[n],'modello voce alterato: '+n
            open(f'{D}/{n}','wb').write(b)
def crea(voce=None):
    """restituisce una funzione frase -> audio (numpy, 44100 Hz)"""
    scarica();import sherpa_onnx as so
    c=so.OfflineTtsSupertonicModelConfig(*[f'{D}/{x}' for x in ('duration_predictor.onnx','text_encoder.onnx','vector_estimator.onnx','vocoder.onnx','tts.json','unicode_indexer.bin','voice.bin')])
    t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=c,num_threads=2)))
    def parla(f):
        g=so.GenerationConfig();g.sid=VOCE if voce is None else voce;g.num_steps=PASSI;g.speed=VEL;g.extra={'lang':'it'};a=np.array(t.generate(f,g).samples);k=np.where(abs(a)>.008*abs(a).max()/.5)[0];return a[max(0,k[0]-400):k[-1]+1200]
    return parla
