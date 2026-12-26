"""python3 kit/accoda.py episodi/ID   controlla il video e lo mette in coda al prossimo orario libero (serve episodi/ID/scheda.json)"""
import sys,os,json,re,shutil,subprocess
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));EP=os.path.abspath(sys.argv[1]);ID=os.path.basename(EP);TZ=ZoneInfo('Europe/Rome')
s=json.load(open(EP+'/scheda.json'));f=EP+'/_lavoro/finale.mp4';C=json.load(open(R+'/coda.json'))
assert re.fullmatch(r'[a-z0-9-]{5,80}',ID),'id non valido'
assert all(x['id']!=ID for x in C),'episodio gia in coda'
assert 10<=len(s['titolo'])<=90 and len(s['fonti'])>=2 and len(s['descrizione'])>40,'scheda incompleta'
p=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f],capture_output=True,text=True,check=True).stdout)
v=[x for x in p['streams'] if x['codec_type']=='video'][0];a=[x for x in p['streams'] if x['codec_type']=='audio']
d=float(p['format']['duration']);assert (v['width'],v['height'])==(1080,1920) and a and 22<=d<=48 and int(p['format']['size'])<40e6,'formato fuori regola'
usati={datetime.fromisoformat(x['quando']).astimezone(TZ).strftime('%F %H:%M') for x in C};ora=datetime.now(TZ);g=ora.date()
assert sum(datetime.fromisoformat(x['quando'])>ora for x in C)<4,'coda gia piena: oggi non servono altri video'
def fasce(g): return ((10,30),(18,0)) if g.weekday()==6 else ((12,30),(18,0))
g+=timedelta(days=1)  # sempre da domani in poi
while True:
    L=[datetime(g.year,g.month,g.day,h,m,tzinfo=TZ) for h,m in fasce(g)];L=[q for q in L if q.strftime('%F %H:%M') not in usati]
    if L: q=L[0];break
    g+=timedelta(days=1)
shutil.copy(f,f'{R}/video/{ID}.mp4')
C.append(dict(id=ID,file=f'video/{ID}.mp4',titolo=s['titolo'],descrizione=s['descrizione']+'\n\nFonti: '+'; '.join(s['fonti'])+'.\nAnimazione originale, schema semplificato. Voce sintetica.\n\n#scienza #curiosità',tag=s['tag'],categoria='27',privacy='public',quando=q.isoformat()))
json.dump(C,open(R+'/coda.json','w'),ensure_ascii=False,indent=2);print('in coda per',q)
