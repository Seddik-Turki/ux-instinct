from common import *
import zipfile
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
tests={'Hold moves piano':'switch.repeat','Select sofa and move it alone':'switch.moved','Undo twice after view click':'switch.undo','Redo twice after view click':'switch.redo','Full sequence with changed view':'switch.pass','Full sequence without view change':'same.pass','Piano alone moves under pointer':'drag.picked','Drag, undo and redo':'drag.pass','Escape rollback':'escape.pass','Focus loss rollback':'blur.pass','Native title selection':'title.caret','Title edit and undo':'title.pass','Touch cancellation restored':'touch.restored','Next touch drag commits':'touch.commit','Touch cycle with undo and redo':'touch.pass','Secondary finger ignored':'two.ignored','Owner continues moving':'two.continued','Two-finger history cycle':'two.pass','Position survives reload':'reload.pass','Move, undo, redo, cancel drag and reload':'persist.pass'}
src=root.parent/'research-177'
rows=[]
for k,m,a in [(k,m,a) for k in tasks for m in models for a in ['control','prior','nudge']]:
 f=out/f"{k}-{m.split('-')[-1]}-{a}.html"
 meta=matches(f)
 assert meta['model']==m and meta['arm']==('nudge' if a=='prior' else a) and meta['hint']==('' if a=='control' else get((src if a=='prior' else root)/'revised.txt').strip())
 row=dict(name=f.stem,model=m,arm=a)
 for name,test in tests.items():
  mode,key=test.split('.')
  r=read(f.with_suffix('.'+mode))
  assert not r.get('issue') and not r['errors'] and r['source']==meta['output'],(f.name,mode,r.get('issue'))
  row[name]=int(r[key])
 for mode in ['drag','escape','blur','touch','two','persist']:
  r=read(f.with_suffix('.'+mode))
  assert r['picked'] and r.get('trusted',True) and r.get('two',True),(f.name,mode)
 rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| Interaction | Without | 2.17.35 | 2.17.37 |','|---|---:|---:|---:|']
for label in tests:table.append('| '+label+' | '+' | '.join(str(sum(x[label] for x in rows if x['arm']==arm))+'/4' for arm in ['control','prior','nudge'])+' |')
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(read(root/'sequence.json'))==1280 and all(len(read(root/('live'+page+'.json')))==16 for page in ['Review','Revision'])
Path('README.md').write_text('# Limelight · Stage planner\n\n[Version comparison](http://127.0.0.1:48731/181/Revision) · [Blind review](http://127.0.0.1:48731/181/Review)\n\n'+get(root/'protocol.md')+'\n\n'+'\n'.join(table)+'\n\n'+get(root/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Limelight-181.zip','w',8) as z:
 for f in [*root.iterdir(),*out.glob('show*'),archive]:
  if not f.is_file() or f.suffix in ['.attempt','.log'] or f.name=='Limelight-181.zip':continue
  z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Limelight-181.zip').testzip()
