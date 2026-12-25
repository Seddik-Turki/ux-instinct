from build import *
import csv,zipfile
qa=read(here/'qa.json')
assert len(qa)==8 and all(x['reopen'] and x['isolated']==x['local']==x['restored'] for x in qa)
rows=[]
for name,pair in files.items():
 for f in pair:
  row=dict(app=f.stem,sha256=sha(f.read_bytes()))
  if f==pair[1]:
   meta=read(f.with_suffix('.json'))
   assert meta['source']==sha(pair[0].read_bytes()) and meta['bridge']==sha(bridge.encode()) and meta['output']==row['sha256']
  for mode in ['native','keyboard','sent','afterSend','ime','access','phone','fast','offline','project','branch','empty','selection','typing','reloadnote','reloadmsg']:
   d=read(here/'outputs'/(f.stem+'.'+mode))
   assert not d.get('errors') and not d.get('issue'),(mode,d.get('issue'))
   if mode.startswith('reload'):
    assert len(d['tests'])==3
    row[mode]=sum(d['tests'])
   else:
    v={k:x for k,x in d.items() if type(x)==bool}
    assert v
    row[mode]=all(not x if k in ['injected','overflow'] else x for k,x in v.items())
  print(f.stem,[k for k,v in row.items() if v is False],row['reloadnote'],row['reloadmsg'])
  rows.append(row)
with open('checks.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0])
 w.writeheader()
 w.writerows(rows)
if Path('README.md').exists():
 with zipfile.ZipFile('Cuehouse-96.zip','w',zipfile.ZIP_DEFLATED) as z:
  for k in ['README.md','history.md','Review.html','field.js','checks.csv','qa.json','build.py','suite.py','reload.py','gallery96.py','qa.py']:z.write(k)
  for f in Path('outputs').glob('*'):z.write(f)
  for pair in files.values():z.write(pair[0],'original/'+pair[0].name)
 with zipfile.ZipFile('Cuehouse-96.zip') as z:assert not z.testzip()
