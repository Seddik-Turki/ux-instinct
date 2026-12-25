from pathlib import Path
import json,statistics,base64,csv,hashlib
def read(f):return json.loads(Path(f).read_text(encoding='utf-8-sig'))
hosts=['frontend','vercel','frontend+vercel']
tags=['original','final']+[h+'-'+m for h in hosts for m in ['alone','active','typed','release']]+['original-large','final-large']
a=Path('artifacts')
table=[];shots={};scores={};totals={};timings={}
for t in tags:
 f=a/t
 build=read(f/'build.json')
 assert build['results']==dict(bundle=0,types=2 if t.endswith('-active') or t=='vercel-release' else 0)
 for path,digest in build['sources'].items():
  src=Path('variants')/(t.removesuffix('-large')+'.tsx') if path.endswith('tasks-table.tsx') else Path('support.ts') if path.endswith('tasks.ts') else Path('fix')/path
  assert hashlib.sha256(src.read_text(encoding='utf8').encode()).hexdigest()==digest,(t,path)
 big=t.endswith('large')
 scores[t]={};totals[t]=0
 for w in ([320,390,768,1360] if big else [390,1360]):
  record=read(f/(str(w)+('-stress' if big else '')+'.json'))
  assert not record['errors'] and (t.endswith('-release') or not record.get('missing')),t
  checks=record['checks' if big else 'results']
  assert len(checks)==(18 if big else 23)
  scores[t][w]=str(sum(checks.values()))+'/'+str(len(checks))
  totals[t]+=sum(checks.values())
  if big:
   assert record['stats']['font'] and len(record['stats']['ms'])==10
   timings[t,w]=statistics.median(record['stats']['ms'])
  for key,passed in checks.items():table.append([t,w,key,int(passed),int(key not in record.get('missing',[]))])
  if not t.endswith(('-active','-release')):
   for p in f.glob(str(w)+'-*.png'):
    shots[t+'/'+p.stem]='data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
print(totals,len(table),len(shots))
def tr(items):return '<tr>'+''.join('<td>'+str(x)+'</td>' for x in items)+'</tr>'
h=''.join(tr([title]+[str(totals[host+'-'+m])+'/46' for m in ['alone','active','typed','release']]) for title,host in zip(['Frontend Design','Vercel guidelines','Both'],hosts))
st=''.join(tr([w,*[scores[t][w] for t in tags[-2:]],*[str(timings[t,w])+' ms' for t in tags[-2:]]]) for w in [320,390,768,1360])
with open('checks.csv','w',newline='') as fp:
 writer=csv.writer(fp);writer.writerow(['variant','width','check','pass','reached']);writer.writerows(table)
html=Path('comparison.in').read_text(encoding='utf-8-sig').replace('APP_HERE',Path('viewer.js').read_text(encoding='utf-8-sig')).replace('HOST_ROWS',h).replace('STRESS_ROWS',st).replace('SCORES_HERE',json.dumps(scores)).replace('SHOTS_HERE',json.dumps(shots))
Path('Before-After.html').write_text(html,encoding='utf8')

