import hashlib,zipfile,sys,json
from pathlib import Path
sys.path.insert(0,str(Path('../research-513').resolve()))
from cases_loader import load
src=Path('../research-521/UX-Instinct-v2.18.34-candidate.zip')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='dae0611dad2aea80780442c7990dba6a016a316da3a3130428ca25db4c9b5369'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 anchor='  if len(compact+visible)<=LIMIT:cue=compact+visible'
 assert s.count(anchor)==1
 s=s.replace(anchor,anchor+"""
  specific=' Tab at 680x360. Fit model + slider.'
  focus=compact
  for old,new in [
   ('Escape/Tab/blur/cancel/lost capture restores pose and redo.', 'Esc/Tab/blur/cancel/lost capture restores pose+redo.'),
   ('Test restored Send & single-line Enter.', 'Test restored Send + 1-line Enter.'),
   ('Clamp pose, keep raw sum.', 'Clamp pose, not sum.'),
   ('Sync tabs by project/field/part.', 'Sync tabs/project/field/part.'),
  ]:
   if len(focus+specific)<=LIMIT:break
   focus=focus.replace(old,new)
  if len(focus+specific)<=LIMIT:cue=focus+specific""".replace('Esc/Tab','Escape/Tab').replace('Clamp pose, not sum.', 'Clamp pose, sum raw.'))
 data[k]=s.encode()
for k in ('README.md','INSTALL.md'):data[k]=data[k].replace(b'2.18.34 candidate',b'2.18.35 candidate')
k='ux-instinct/references/visual-review.md'
data[k]=data[k].replace(b'Preserve the design at full size.',b'At 680 x 360 reserve room for the slider before sizing the scene. Check the canvas and its container together. Keep the artwork clear of captions and toolbars. On keyboard focus reveal both the model and the slider. Preserve the chosen camera and zoom. Drag without moving the page. Preserve the design at full size.')
data['test_sight.py']=data['test_sight.py'].replace(b'Show part with slider',b'Tab at 680x360. Fit model + slider')
dest=Path('UX-Instinct-v2.18.35-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
a=load(Path('../research-521/release/package/route.py'))
b=load(Path('release/package/route.py'))
rows=[]
for p in sorted(Path('..').glob('research-*/brief.txt')):
 if not p.parent.name[9:].isdigit() or int(p.parent.name[9:])>516:continue
 q=p.read_text(encoding='utf8').strip()
 x,y=[m.guidance(q,True) or '' for m in (a,b)]
 if p.parent.name=='research-515':
  Path('cue.txt').write_text(y)
  assert 'Tab at 680x360' in y
 assert len(y)<=1450 and (x==y or 'Tab at 680x360' in y),p
 rows.append([p.parent.name,x!=y,len(x),len(y)])
Path('delta.json').write_text(json.dumps(rows))
print(len(rows),sum(r[1] for r in rows),max(r[3] for r in rows))
