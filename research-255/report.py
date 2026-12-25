import csv,json,math,hashlib
from pathlib import Path
rows=[]
for name in ['original','adjusted']:
 tests={}
 for mode in ['steady','fixed','shift','narrow','cancel','reverse']:
  x=tests[mode]=json.loads(Path(name+'.'+mode).read_text())
  assert x['source']==hashlib.sha256(Path(name+'.html').read_bytes()).hexdigest() and not x['errors'] and x['trusted'] and x['picked']
  assert x['afterBox']['y']-x['beforeBox']['y']==dict(steady=0,fixed=0,reverse=-52).get(mode,52)
  if mode=='cancel':assert x['release']==x['undo']==x['redo']==x['start']
  else:assert x['pass']
  expected=tests['steady' if mode in ('shift','steady') else 'fixed']
  if name=='adjusted' and mode!='cancel':assert x['release']==expected['release']
  rows.append(dict(app=name,mode=mode,delta=round(math.dist(x['preview'][1],x['release'][1]),4),history=x['pass'],cancelled=x['start']==x['release']))
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
