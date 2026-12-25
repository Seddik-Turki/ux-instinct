from generate import *
from deck import mapping
import csv,tiktoken
verify()
assert json.loads(P('final-lock.json').read_text(encoding='utf-8-sig'))['Hash'].lower()==digest(P('final_checks.py').read_bytes())
assert json.loads(P('check-lock.json').read_text(encoding='utf-8-sig'))[1]['Hash'].lower()==digest(P('runtime.js').read_bytes())
for folder in ['corrected','confirmed']:assert len(list(P(folder).glob('*.json')))==48
enc=tiktoken.get_encoding('o200k_base')
rows={};diff=[]
for j,s in jobs():
 uid=j['id']
 a,b,g=[json.loads(P(d,uid+'.json').read_text()) for d in ['corrected','confirmed','runs']]
 assert a['sha']==b['sha']==g['sha']==digest(P('runs',uid+'.html').read_bytes())
 assert digest(s.encode())==g['sent']
 raw=prompt(j['app'])
 for x in set(a['checks'])|set(b['checks']):
  if a['checks'].get(x)!=b['checks'].get(x):diff.append((uid,x))
 j.update(score=sum(a['checks'].values()),replay=sum(b['checks'].values()),tokens=len(enc.encode(s[:len(s)-len(raw)])),cards=','.join(route.select(raw)[0]) if s!=raw else '',checks=a['checks'],errors=a['errors'],sha=g['sha'])
 rows[uid]=j
 if len(a['checks'])!=8 or a['errors']:print(uid,'issue',a['errors'],a['notes'])
def save(name,data):
 with open(name,'w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(data)
save('builds.csv',[list(j),*[list(x.values()) for x in rows.values()]])
print('replay differences',diff)
save('variations.csv',[['id','check'],*diff])
def group(k):
 return [x for x in rows.values() if k in ['all',x['app'],x['model'],x['rep']]]
def sums(data):
 return [sum(x['score'] for x in data if x['arm']==a) for a in ['alone','skill']]
table=[]
for k in ['all',*cases,*models,1,2,3]:
 sub=group(k);print(k,sums(sub),len(sub)*4)
 if k in cases:
  t=next(x for x in sub if x['arm']=='skill')
  print('  ',t['tokens'],t['cards'])
  for check in dict.fromkeys(z for r in sub for z in r['checks']):
   scores=[sum(x['checks'].get(check,0) for x in sub if x['arm']==a) for a in ['alone','skill']]
   table.append([k,check,*scores,scores[1]-scores[0]])
save('behaviors.csv',[['app','check','baseline','skill','delta'],*table])
pairs=[];matrix=[]
for k in cases:
 for m in models:
  values=[[next(x['score'] for x in rows.values() if (x['app'],x['model'],x['rep'],x['arm'])==(k,m,r,a)) for r in (1,2,3)] for a in ('alone','skill')]
  print(k,m,values)
  pairs+=list(zip(*values))
  matrix.append([k,m,*values[0],*values[1]])
save('runs.csv',[['app','model','base1','base2','base3','skill1','skill2','skill3'],*matrix])
print('wins ties losses',sum(x<y for x,y in pairs),sum(x==y for x,y in pairs),sum(x>y for x,y in pairs))
print('perfect',*[sum(p[i]==8 for p in pairs) for i in (0,1)])
print('unique',len({x['sha'] for x in rows.values()}))
print('checks',sorted(table,key=lambda x:x[-1])[:4],sorted(table,key=lambda x:x[-1])[-6:])
P('briefs.md').write_text('# Exact base prompts\n\n'+ '\n\n'.join('## '+k+'\n\n~~~\n'+prompt(k)+'\n~~~\n\nFrozen router output for the treatment\n\n~~~\n'+route.select(prompt(k))[1]+'\n~~~' for k in cases),encoding='utf8')

