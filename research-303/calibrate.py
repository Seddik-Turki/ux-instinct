from choices import *
import workflow,choices
prior=root.parent/'research-297'
repaired=root.parent/'research-302'
controls=read(prior/'selectors.json')
workflow.cfg=choices.cfg=controls
exec(get(prior/'frames.py'),dict(extra=extra))
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(controls):
  if not name.endswith('nudge'):continue
  src=prior/'conflicts'/(name+'.note.json')
  d=read(src)
  assert d['source']==read(repaired/(name+'.json'))['original']
  for role,base in [('original',prior/'outputs'),('repair',repaired)]:
   f=base/(name+'.html')
   digest=sha(f.read_bytes())
   assert digest==read(f.with_suffix('.json'))['output']
   with application(b,f,1280) as (tab,errors):
    r=dict(source=digest,seed=sha(src.read_bytes()),errors=errors)
    test(tab,name,'note',d,r)
    row=dict(name=name,role=role,source=digest,seed=r['seed'],errors=errors,ok=r['ok'],exact=[x.get('exact') for x in r['steps']])
    rows.append(row)
    print(name,role,row['exact'],errors,flush=True)
    assert not errors and r['ok']==(role=='repair') and row['exact']==([True,True] if role=='repair' else [False])
 b.close()
assert len(rows)==8
Path('calibrated.json').write_text(json.dumps(rows,indent=2))
