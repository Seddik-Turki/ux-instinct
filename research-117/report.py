from common import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
rows=[]
for k in tasks:
 for m in models:
  for a in ['control','prior','nudge']:
   f=out/f"{k}-{m.split('-')[-1]}-{a}.html"
   meta=matches(f)
   assert meta['model']==m
   if a!='nudge':
    source=root.parent/'research-114/outputs'/f.name.replace('prior','nudge')
    assert source.read_bytes()==f.read_bytes()
   else:assert meta['hint']==get(root/'revised.txt').strip()
   row=dict(run=k[-1],model=m,arm=a,sha256=meta['output'])
   for case,fields in [('hold','repeat grouped redo taps all'),('holdblur','all'),('repeat','caret'),('tab','onlyDrum')]:
    data=read(f.with_suffix('.'+case))
    assert not data.get('issue') and not data.get('errors'),(f,case,data.get('issue'))
    for field in fields.split():row[case+'_'+field]=int(data[field])
   rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| Test | No skill | Earlier | Revised |','|---|---:|---:|---:|']
for key,label in zip(list(rows[0])[4:],['Repeats move','One undo for hold','Redo full end position','Two separate taps','All steps','All steps after blur with keyup missing','Native title selection','Tab then Right']):
 table.append('| '+label+' | '+' | '.join(str(sum(r[key] for r in rows if r['arm']==a))+'/4' for a in ['control','prior','nudge'])+' |')
print(*table,sep='\n')
for page in ['Review','Revision']:
 data=read(root/('live'+page+'.json'))
 assert len(data)==16 and not any(r.get('issue') for r in data)
 print(page,[(a,sum(r.get('undo',False) and r['right'] for r in data if r['app'].endswith(a))) for a in ('control','prior','nudge')],sum(r['scroll'] for r in data))
Path('README.md').write_text("""# Bayline · Held keys

[No skill vs revised](http://127.0.0.1:48731/117/Review) · [Earlier vs revised](http://127.0.0.1:48731/117/Revision)

"""+get(root/'protocol.md')+'\n\n'+'\n'.join(table)+"""

The first test records actual coordinates after the first keydown and six repeat events. One Undo must return the kiln to its starting location. Redo must return to the final location. Two separate taps are then undone in reverse order. Partial undo can pass redo alone. The blur test dispatches window blur after movement and withholds keyup until after the history checks. It is a simulation. The native title test replaces one character using Shift+Left while keeping the kiln in place.

The prior builds are from 114. Control means no skill, prior means 2.17.16 and nudge means 2.17.18. Results are from two samples per model per condition on this one brief. No live installation and no extra design skill. The hosted builds received local hook output inline. This tests routing and implementation, not skill discovery. Each live comparison was checked at phone and desktop widths. Standalone galleries contain the builds. Submit needs the local review hub. Reproduction scripts use neighboring research directories. No votes included.
"""+get(root/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Bayline-117.zip','w',8) as z:
 for f in [*root.glob('*.py'),*root.glob('*.js'),*root.glob('*.txt'),*root.glob('*.md'),root/'results.csv',root/'freeze.json',root/'Review.html',root/'Revision.html',*root.glob('live*.json'),*out.glob('stage*'),archive]:
  if f.parent==out and f.suffix in ['.attempt','.html','.json']:continue
  z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Bayline-117.zip').testzip()


