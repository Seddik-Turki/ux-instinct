from common import *
import zipfile
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
tests={'Hold moves capsule':'switch.repeat','Select rover and move it alone':'switch.moved','Undo twice after view click':'switch.undo','Redo twice after view click':'switch.redo','Full sequence with changed view':'switch.pass','Full sequence without view change':'same.pass','Capsule alone moves under pointer':'drag.picked','Drag, undo and redo':'drag.pass','Escape rollback':'escape.pass','Focus loss rollback':'blur.pass','Native title selection':'title.caret','Title edit and undo':'title.pass','Touch cancellation restored':'touch.restored','Next touch drag commits':'touch.commit','Touch cycle with undo and redo':'touch.pass','Secondary finger ignored':'two.ignored','Owner continues moving':'two.continued','Two-finger history cycle':'two.pass','Position survives reload':'reload.pass','Reload mid-drag restores committed position':'persist.retained','Move undo redo and reload mid-drag':'persist.pass','Orbit then Right and Left':'orbit.pass'}
src=root.parent/'research-177'
rows=[]
for k,m,a in [(k,m,a) for k in tasks for m in models for a in ['control','nudge']]:
 f=out/f"{k}-{m.split('-')[-1]}-{a}.html"
 meta=matches(f)
 assert meta['model']==m and meta['arm']==('nudge' if a=='prior' else a) and meta['hint']==('' if a=='control' else get((src if a=='prior' else root)/'revised.txt').strip())
 row=dict(name=f.stem,model=m,arm=a)
 for name,test in tests.items():
  mode,key=test.split('.')
  r=read(f.with_suffix('.'+mode))
  assert not r.get('issue') and not r['errors'] and r['source']==meta['output'],(f.name,mode,r.get('issue'))
  row[name]=int(r[key] and (key not in ['undo','redo'] or (r['repeat'] and r['moved'])))
 for mode in ['drag','escape','blur','touch','two','persist']:
  r=read(f.with_suffix('.'+mode))
  assert r['picked'] and r.get('trusted',True) and r.get('two',True),(f.name,mode)
 v=read(f.with_suffix('.views'))
 assert v['source']==meta['output'] and not v.get('issue') and not v['errors']
 for axis in ['horizontal','vertical']:
  for view in ['front','right','back','left']:
   row[view+' '+axis]=int(v[view][axis])
  row['All four '+axis]=int(all(row[x+' '+axis] for x in ['front','right','back','left']))
 for w in [1280,607,390]:
  t=read(f.with_suffix('.tab'+str(w)))
  assert t['source']==meta['output'] and not t['errors'] and not t.get('issue')
  row['Tab Enter move undo redo at '+str(w)]=int(t['pass'])
 for w in [390,1280]:
  i=read(f.with_suffix('.ink'+str(w)))
  assert i['source']==meta['output'] and not i.get('issue') and not i['errors']
 sw=read(f.with_suffix('.sweep'))
 assert sw['source']==meta['output'] and not sw['errors']
 row['No excess document width detected']=int(all(o<=1 for _,o in sw['rows']))
 row['No DOM collision flags']=int(not any(x['hits'] for x in read(f.with_suffix('.layout')).values()))
 rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| Interaction | Without | 2.17.48 |','|---|---:|---:|']
for label in list(rows[0])[3:]:table.append('| '+label+' | '+' | '.join(str(sum(x[label] for x in rows if x['arm']==arm))+'/4' for arm in ['control','nudge'])+' |')
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
assert len(read(root/'sequence.json'))==640
panels=read(root/'liveReview.json')
assert len(panels)==16 and all(x['match'] for x in panels)
Path('README.md').write_text('# Orbit Hall · Camera-relative movement\n\n[Blind review](http://127.0.0.1:48731/218/Review)\n\n'+get(root/'protocol.md')+'\n\n'+'\n'.join(table)+'\n\n'+get(root/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Orbit Hall-218.zip','w',8) as z:
 for f in [*root.iterdir(),*out.glob('show*'),archive,root/'fix/route.py',root/'fix/library.json']:
  if f.name in ['target.py','inspect_drag.py','target.jpg','finaltwo.py','build_report.py']:continue
  if not f.is_file() or f.suffix in ['.attempt','.log','.initial','.zip'] and f!=archive or 'vote' in f.name.lower() or 'ballot' in f.name.lower() and f.suffix!='.py':continue
  z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Orbit Hall-218.zip').testzip()
