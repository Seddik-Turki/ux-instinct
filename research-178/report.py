from pathlib import Path
import json,zipfile,csv
read=lambda p:json.loads(Path(p).read_text())
rows=[]
for mode in ['same','switch']:
 for arm in ['control','prior','nudge']:
  for p in sorted(Path().glob('*-'+arm+'.'+mode+'.json')):
   r=read(p)
   assert not r['errors'] and not r.get('issue')
   rows.append(dict(app=p.name.split('.')[0],mode=mode,arm=arm,**{k:r[k] for k in ['repeat','camera','focus','moved','undo','redo','pass']}))
assert len(rows)==24
with open('results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
assert len(read('sequence.json'))==512
live=read('soloReview.json')+read('soloRevision.json')
assert len(live)==32 and all(not r.get('issue') for r in live)
table=['| Sequence | Without | 2.17.16 | 2.17.18 |','|---|---:|---:|---:|']
for mode in ('same','switch'):
 for k in ('repeat','moved','undo','redo','pass'):
  table.append('| '+mode+' · '+k+' | '+' | '.join(str(sum(r[k] for r in rows if r['arm']==a and r['mode']==mode))+'/4' for a in ('control','prior','nudge'))+' |')
print(*table,sep='\n')
Path('README.md').write_text("""# Bayline · Selection and view changes

[Blind comparison](http://127.0.0.1:48731/178/Review) · [Earlier vs later](http://127.0.0.1:48731/178/Revision)

Hold Right on the kiln for five keydowns. Release, select the workbench and tap Right. Undo twice then redo twice. Repeat with a change to the top view between objects. All three positions must agree at each step, including the untouched shelving.

"""+'\n'.join(table)+"""

The two paths give the same full-cycle results. This supports keeping the held-key guidance. It does not demonstrate an independent gain from changing view. The redo column measures the final two positions in the sequence and can pass even if Undo only reverses part of the held movement.

These are new measurements on 12 earlier study 117 apps, one 3D brief in Edge. The test reuses study 177 with different object labels and the older coordinate reader. Camera activation uses a visible view control plus a changed canvas screenshot. It does not check a camera matrix. Two live galleries passed disposable vote tests and 512 replay row checks. The live panel smoke tests cover movement at 390 and 1280 pixels in Solo. The exact history tests run against standalone originals.
""",encoding='utf8')
with zipfile.ZipFile('Bayline-178.zip','w',8) as z:
 for p in Path().iterdir():
  if p.is_file() and p.suffix!='.zip':z.write(p)
assert not zipfile.ZipFile('Bayline-178.zip').testzip()
