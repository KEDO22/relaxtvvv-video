"""python3 kit/accoda.py episodi/ID    controlla il video finito e lo mette in coda al primo orario libero
Short: lunedi, mercoledi, venerdi 18:30. Video lunghi: domenica 14:00. Lo script Google pubblica all'orario scritto in coda.json."""
import sys, os, json, re, shutil, subprocess
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); EP = os.path.abspath(sys.argv[1]); ID = os.path.basename(EP); TZ = ZoneInfo('Europe/Rome')
s = json.load(open(EP + '/scheda.json', encoding='utf-8')); f = EP + '/_lavoro/finale.mp4'; C = json.load(open(R + '/coda.json', encoding='utf-8')); lungo = s['formato'] == 'lungo'; ora = datetime.now(TZ); Q = lambda x: datetime.fromisoformat(x['quando']).astimezone(TZ)
assert re.fullmatch(r'[a-z0-9-]{5,80}', ID), 'id non valido'; assert all(x['id'] != ID for x in C), 'episodio gia in coda'
for k in ('titolo', 'descrizione', 'inglese', 'fonti', 'tag', 'filone'): assert s.get(k), f'manca {k} in scheda.json'
assert 10 <= len(s['titolo']) <= 90 and 10 <= len(s['inglese']['titolo']) <= 90 and len(s['fonti']) >= 2 and 4 <= len(s['tag']) <= 12 and len(s['descrizione']) > 80 and len(s['inglese']['descrizione']) > 60, 'scheda incompleta'
assert s['filone'] in ('dentro', 'sotto', 'intorno'), 'filone: dentro, sotto o intorno (vedi TEMI.md)'
assert re.match(r"Cosa c'è (sotto|dentro|intorno)", s['titolo']), 'il titolo comincia con: Cosa c\'è sotto/dentro/intorno (vedi TEMI.md)'
if not lungo: u = [x for x in C if x.get('formato') == 'corto']; assert not u or u[-1].get('filone') != s['filone'], 'stesso filone dello Short precedente: cambia'
assert not re.search(r'[<>]', json.dumps(s, ensure_ascii=False)), 'YouTube non accetta < e >'
p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f], capture_output=True, text=True, check=True).stdout); v = [x for x in p['streams'] if x['codec_type'] == 'video'][0]; a = [x for x in p['streams'] if x['codec_type'] == 'audio']; d = float(p['format']['duration']); mb = int(p['format']['size']) / 2 ** 20
if lungo: assert (v['width'], v['height']) == (1920, 1080) and a and 480 <= d <= 720 and mb < 44, f'fuori regola: {d:.0f} s, {mb:.0f} MB (servono 8-12 minuti, meno di 44 MB)'; assert os.path.getsize(EP + '/_lavoro/miniatura.png') < 2e6
else: assert (v['width'], v['height']) == (1080, 1920) and a and 40 <= d <= 85 and mb < 13, f'fuori regola: {d:.0f} s, {mb:.0f} MB (servono 40-85 secondi, meno di 13 MB)'; assert '#shorts' in s['titolo'].lower(), 'il titolo dello Short deve finire con #shorts'
giorni, ore = ((6,), (14, 0)) if lungo else ((0, 2, 4), (18, 30)); tipo = lambda x: x.get('formato', 'lungo' if x.get('miniatura') else 'corto')
futuri = [x for x in C if Q(x) > ora and tipo(x) == s['formato']]; assert len(futuri) < (2 if lungo else 4), 'coda gia piena: oggi non servono altri video'
presi = {Q(x).strftime('%F %H:%M') for x in C}; g = ora.date()
while True:
    q = datetime(g.year, g.month, g.day, *ore, tzinfo=TZ)
    if g.weekday() in giorni and q > ora + timedelta(hours=2) and q.strftime('%F %H:%M') not in presi: break
    g += timedelta(days=1)
os.makedirs(R + '/video', exist_ok=True); shutil.copy(f, f'{R}/video/{ID}.mp4'); x = dict(id=ID, formato=s['formato'], filone=s['filone'], file=f'video/{ID}.mp4')
if lungo: shutil.copy(EP + '/_lavoro/miniatura.png', f'{R}/video/{ID}.png'); x['miniatura'] = f'video/{ID}.png'
x.update(titolo=s['titolo'], descrizione=s['descrizione'].strip() + '\n\nFonti: ' + '; '.join(s['fonti']) + '.\nAnimazione originale, disegni semplificati e in parte non in scala. Voce sintetica.\n\n' + ' '.join(s.get('hashtag', ['#curiosità', '#8bit'])),
         inglese=dict(titolo=s['inglese']['titolo'], descrizione=s['inglese']['descrizione'].strip() + '\n\nOriginal animation, simplified drawings, partly not to scale. Synthetic voice.'), tag=s['tag'], categoria='27', privacy='public', quando=q.isoformat())
assert len(x['descrizione']) < 4800 and len(','.join(s['tag'])) < 450; C.append(x)
for y in C:   # i video gia usciti da piu di 14 giorni si tolgono dalla cartella (restano nell'elenco)
    if Q(y) < ora - timedelta(days=14):
        for k in ('file', 'miniatura'):
            if y.get(k) and os.path.exists(f'{R}/{y[k]}'): os.remove(f'{R}/{y[k]}')
json.dump(C, open(R + '/coda.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('in coda per', q.strftime('%A %d/%m/%Y %H:%M'), '|', x['titolo'])
