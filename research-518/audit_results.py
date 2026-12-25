from jobs import *
import csv,collections,base64
rows=list(jobs());assert len(rows)==36
tokens=collections.Counter(); grp=collections.Counter()
for n,k,m,a,f,r in rows:
 assert r['rc']==0 and r['valid'] and not r['traces'] and len(r['usage'])==1
 tokens.update(r['usage'][0]);grp[m,a]+=1
for m in ['gpt-6.2-sol','gpt-6.3-astra']:
 for a in ['control','prior','nudge']:assert grp[m,a]==6
print('36 completed',tokens)
apps={(n,k,m,a):render(f) for n,k,m,a,f,r in rows}
for num,baseline in [(518,'control'),(519,'prior')]:
 data=(folder(num)/'Review.html').read_bytes()
 trials=json.JSONDecoder().raw_decode(data.decode('utf8').split('const records=',1)[1])[0]
 assert len(trials)==12
 seen=set()
 for row in trials:
  _,study,j=row['id'].split('-');n=int(study);k='show'+str(int(j)//2+1);m=row['model']
  for i,a in enumerate([baseline,'nudge']):
   key=n,k,m,a
   assert key not in seen and apps[key]==row['apps'][i];seen.add(key)
   pics=row['samples'][i]
   assert len(pics)==5 and len(set(pics))==5
   for pic in pics.values():assert base64.b64decode(pic).startswith(bytes([255,216]))
 assert len(seen)==24
 print(num,'12 matched pairs, 120 picture entries',sha(data))
for name in ['chat','stage']:
 rows=list(csv.DictReader(Path(name+'-results.csv').open()))
 assert len(rows)==(24 if name=='chat' else 12)
 assert all(all(v for v in r.values()) for r in rows)
 for m in ['gpt-6.2-sol','gpt-6.3-astra']:
  for arm in ['control','prior','nudge']:
   subset=[r for r in rows if r['model']==m and r['arm']==arm]
   print(name,m,arm,len(subset),{k:sum(r[k]=='True' for r in subset) for k in rows[0] if any(r[k]=='False' for r in rows)})
for n in [509,515,516]:
 snaps=list(Path('frames').glob(str(n)+'-*.json'))
 assert len(snaps)==36
 for p in snaps:
  t=read(p)
  assert not t['errors'] and t['stats'][2]==0 and t['encoding']=='UTF-8'
 print(n,'opening flags',sum(bool(read(p)['geom']['total']) for p in snaps))
