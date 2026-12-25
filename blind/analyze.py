"""Unmask only after both sets of 96 browser reports exist."""
from generate import *
from statistics import mean,stdev
from collections import Counter,defaultdict
import tiktoken,csv
verify()
for f,r in zip(['score.py','monitor.py'],json.loads(P('scorer-lock.json').read_text(encoding='utf-8-sig'))):
 assert digest(P(f).read_bytes()).upper()==r['Hash']
for d in ['results','replay']:
 assert len(list(P(d).glob('*[0-9].json')))==96,d
enc=tiktoken.get_encoding('o200k_base')
rows=[];differences=[];seen=set()
for job,s in jobs():
 uid=job['id']
 a,b,m=[json.loads(P(d,uid+'.json').read_text()) for d in ['results','replay','runs']]
 assert m['sent']==job['sent'] and m['sha']==a['sha']==b['sha']==digest(P('runs',uid+'.js').read_bytes())
 assert len(a['checks'])==8 and list(a['checks'])==list(b['checks'])
 for name,ok in a['checks'].items():
  if ok!=b['checks'][name]:differences.append([uid,name,ok,b['checks'][name]])
 raw=prompt(job['app'],job['host'])
 job.update(checks=a['checks'],score=sum(a['checks'].values()),second=sum(b['checks'].values()),errors=a['errors'],code=m['sha'],extra=len(enc.encode(s[:len(s)-len(raw)])),topics=route.select(raw)[0] if s!=raw else [],input=m['usage'].get('input_tokens'),output=m['usage'].get('output_tokens'))
 rows.append(job)
seen={r['code'] for r in rows}
print('unique',len(seen),'differences',differences,'page errors',[(r['id'],r['errors'][:1]) for r in rows if r['errors']])
print('repeats per arm',Counter((r['arm'],r['score']) for r in rows))
def group(r):return r['app'],r['model'],r['host']
def detail(rs):
 clusters=defaultdict(list)
 for r in sorted(rs,key=lambda x:x['rep']):clusters[group(r)].append(r['score'])
 return dict(total=sum(r['score'] for r in rs),possible=len(rs)*8,perfect=sum(r['score']==8 for r in rs),perfect3=sum(min(v)==8 for v in clusters.values()),stable=sum(min(v)==max(v) for v in clusters.values()),mean_range=round(mean(max(v)-min(v) for v in clusters.values()),3),worst=min(r['score'] for r in rs),rounds=[sum(r['score'] for r in rs if r['rep']==i) for i in range(1,4)])
for x in ['all',*cases,*models,*hosts]:
 print(x,[detail([r for r in rows if r['arm']==a and x in ('all',*group(r))]) for a in ['alone','skill']])
by={(group(r),r['rep'],r['arm']):r for r in rows}
pairs=[(r,by[group(r),r['rep'],'skill']) for r in rows if r['arm']=='alone']
print('wins ties losses',Counter((b['score']>a['score'])-(b['score']<a['score']) for a,b in pairs))
print('3-run net',Counter(sum(b['score']-a['score'] for a,b in pairs if group(a)==g) for g in set(map(group,rows))))
changes=[]
for k in cases:
 sub=[(a,b) for a,b in pairs if a['app']==k]
 for name in sub[0][0]['checks']:
  left,right=([r['checks'][name] for r in side] for side in zip(*sub))
  changes.append([k,name,sum(left),sum(right),sum(y and not x for x,y in zip(left,right)),sum(x and not y for x,y in zip(left,right))])
 print(k,sub[0][1]['topics'],sub[0][1]['extra'])
def save(name,data):
 with open(name,'w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(data)
save('behavior.csv',[['app','behavior','alone_of_12','skill_of_12','gains','losses'],*changes])
save('disagreement.csv',[['id','behavior','first','replay'],*differences])
keys=list(rows[0])
save('builds.csv',[keys,*[[json.dumps(r[x]) if isinstance(r[x],(dict,list)) else r[x] for x in keys] for r in rows]])
P('Report.html').write_text(P('template.html').read_text(encoding='utf-8-sig').replace('ROWSHERE',json.dumps(rows).replace('<',r'\u003c')).replace('DIFFHERE',str(len(differences))),encoding='utf8')

