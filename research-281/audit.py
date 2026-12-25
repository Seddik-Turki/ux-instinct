from pathlib import Path
import csv,json,hashlib,sys
get=lambda p:json.loads(p.read_text(encoding='utf8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
here=Path.cwd()
sets=[]
prompts=set()
def record(p,digest):
 d=get(p)
 assert d['source']==digest and not d.get('issue') and not d.get('errors'),p
 return d
for n in [278,280]:
 base=here.parent/f'research-{n}'
 freeze=get(base/'freeze.json')
 assert all(sha(base/k)==v for k,v in freeze['files'].items())
 for f in sorted((base/'outputs').glob('*.html')):
  name=f.stem
  meta=get(f.with_suffix('.json'))
  digest=sha(f)
  assert digest==meta['output'] and meta['valid']
  assert meta['prompt']==freeze['prompts'][meta['app']]
  prompts.add(meta['prompt'])
  if n==280 and name.endswith('control'):
   for suffix in ['.html','.json','.offline','.peer','.1280','.390','.320','.600','.768']:
    assert sha(f.with_suffix(suffix))==sha(base.parent/'research-278/outputs'/f.with_suffix(suffix).name)
   continue
  if not (here/f'focus-{n}'/(name+'.json')).exists() and '--partial' in sys.argv:continue
  assert meta['hint']==('' if name.endswith('control') else (base/'revised.txt').read_text().strip())
  off,peer=[record(f.with_suffix('.'+s),digest) for s in ['offline','peer']]
  repeat,focus,keys=[record(here/(prefix+str(n))/(name+'.json'),digest) for prefix in ['','focus-','keys-']]
  assert all(d['setup'] for d in [off,peer,repeat,focus]),name
  assert all(not keys[k].get('issue') and not keys[k]['errors'] for k in ('note','chat'))
  sizes=[record(f.with_suffix('.'+str(w)),digest)['layout'] for w in [320,390,600,768,1280]]
  sets.append(dict(arm='control' if name.endswith('control') else str(n),name=name,model=meta['model'],offline=off['ok'],pending=off['sent']['pending'],peer=peer['ok'],history=peer['undo'] and peer['redo'],twice=repeat['pass'],typing=focus['typedOK'],selection=focus['selection'],focusRecovery=focus['pass'],arrows=keys['note']['ok'] and keys['chat']['ok'],overlaps=sum(bool(x['hits']) for x in sizes),overflow=sum(x['overflow'] for x in sizes),digest=digest))
assert len(prompts)==1 and len(sets)==len(set(x['digest'] for x in sets))
for a in ['control','278','280']:
 rows=[x for x in sets if x['arm']==a]
 print(a,len(rows),{k:sum(x[k] for x in rows) for k in list(sets[0])[3:-1]})
if '--partial' not in sys.argv:
 assert len(sets)==12
 with open('paired.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=sets[0]);w.writeheader();w.writerows(sets)
