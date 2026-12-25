from study import *
import csv
rows=[]
for f in sorted(out.glob('show*.html')):
 n=f.stem
 meta=read(f.with_suffix('.json'))
 assert meta['prompt']==sha(prompt(meta['app']).encode()) and sha(f.read_bytes())==meta['output']
 assert meta['hint']==('' if meta['arm']=='control' else get(root/'revised.txt').strip())
 if '--partial' in sys.argv and not f.with_suffix('.fit1280').exists():continue
 def check(path):
  d=read(path)
  assert d['source']==meta['output'] and not d.get('issue') and not d.get('errors'),(path,d.get('issue'),d.get('errors'))
  return d
 r=dict(name=n,arm=meta['arm'],model=meta['model'],source=meta['output'])
 for k in ['chat','note','saved']:
  d=check(root/(n+'.'+k+'.json'))
  assert d['first'].startswith('Lime 618 ')
  r[k+'Shared']=d['shared']
  r[k+'Accepted']=bool(d.get('accepted'))
  r[k+'Stable']=bool(d.get('stable'))
  r[k+'OK']=bool(d.get('ok'))
  if d.get('ok'):
   expected='' if k=='chat' else 'Rose 972 '+d['first'][9:]
   assert all(d[j]==expected for j in ['other','return','undo','redo','fresh']),(n,k)
   if k=='chat':assert d['freshCopies']==1 and list(d['copies'].values())==[1,1,1]
 for k in ['note','chat']:
  src=root/'conflicts'/(n+'.'+k+'.json')
  d=check(src)
  a=check(src.with_suffix('.choice'))
  assert a['seed']==sha(src.read_bytes())
  r[k+'Setup']=d['setup']
  r[k+'Recovered']=a['ok'] and d['setup']
  if r[k+'Recovered']:
   assert all(d['stored']) and all(q['exact'] for q in a['steps'])
   if k=='note':assert len(a['steps'])==2
   if k=='chat':assert a['steps'][0]['copies']==1 and not a['steps'][0]['wrong']
 for mode in ['keys','browser']:
  r[mode]=None
  if r['chatRecovered']:
   d=check(root/'after_send'/(n+'.'+mode+'.json'))
   r[mode]=d['ok']
 for mode in ['offline','peer']:
  d=check(f.with_suffix('.'+mode))
  assert d['setup'],(n,mode)
  r[mode]=d['ok']
 fits=[check(f.with_suffix('.fit'+str(w)))[k] for w in [320,390,600,768,1280] for k in ['chat','note']]
 r['arrow']=sum(d['arrow'] for d in fits)
 r['layoutFlags']=sum(bool(d['hits'] or d['overflow'] or not d['fits']) for d in fits)
 rows.append(r)
for arm in ['control','nudge']:
 g=[r for r in rows if r['arm']==arm]
 if g:print(arm,len(g),{k:sum((x[k] or 0) for x in g) for k in list(g[0])[4:]})
if '--partial' not in sys.argv:
 assert len({x['source'] for x in rows})==len(rows)==8
 with open('scores.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
