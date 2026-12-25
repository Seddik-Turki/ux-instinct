from pathlib import Path
import sys,json,re,base64,csv
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-270'))
from common import *
rows=[];results=[]
sample='--sample' in sys.argv
for i in [1,2]:
 for model in models:
  key='show'+str(i)+'-'+model.split('-')[-1]
  if sample and not (lab/'275'/(key+'-nudge.json')).exists():continue
  apps=[];samples=[];probes=[]
  for n,arm in [(270,'control'),(270,'nudge'),(275,'nudge')]:
   name=key+'-'+arm
   d=read(lab/str(n)/(name+'.json'))
   src=lab.parent/('research-'+str(n))
   f=src/'outputs'/(name+'.html')
   meta=read(f.with_suffix('.json'))
   assert meta['model']==model and meta['output']==d['source']==sha(f.read_bytes())
   assert meta['prompt']==read(src/'freeze.json')['prompts']['show'+str(i)]
   assert d.get('valid') and not d['errors'] and not d.get('issue'),(n,name,d.get('issue'))
   hold=read(lab/str(n)/(name+'.hold'))
   assert hold['source']==d['source'] and not hold['errors']
   results.append(dict(version=str(n) if arm=='nudge' else 'control',name=name,repeats=hold["movement"],history=hold["ok"],**{k:d[k] for k in ('persistent','leak','ok')}))
   if arm=='control':continue
   apps.append(render(get(f)))
   def image64(path):return base64.b64encode(path.read_bytes()).decode()
   samples.append({str(w):image64(f.with_suffix('.'+str(w)+'initial.jpg')) for w in [320,390,600,768,1280]})
   steps=['start','saved','first','preview','returned']
   probes.append(dict(hold=[hold[k] for k in ['start','move0','move1','move2','move3','tap','undoTap','undoHold','redoHold','redoTap']],reload=[d[k] for k in steps],images={'reload'+k:image64(lab/str(n)/(name+'.'+k+'.jpg')) for k in steps}))
  rows.append(dict(id='reload277-'+key,label='Strata · Reload · '+str(len(rows)+1),model=model,apps=apps,trace=probes,samples=samples,task='Move the blue planet. Choose Reopen to check the saved position. In the replay compare the last committed placement with a drag interrupted by reload. Then hold Right, tap it once more and undo twice.'))
if not sample:
 assert len(rows)==4 and len(results)==12
 with open('results.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=results[0]);w.writeheader();w.writerows(results)
 for v in ['control','270','275']:
  print(v,[sum(d[k] for d in results if d['version']==v) for k in ['persistent','leak','ok']])
exec(get(lab/'template.py'))
