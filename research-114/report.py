from common import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
rows=[]
checks={'List → Right':'navigation.moved','Tab → Right':'tab.onlyDrum','Tab → Enter → Right':'enter.onlyDrum','Canvas → Right':'canvasKeys.rightOnly','List nudge undo and redo':'navigation.undo navigation.redo','Keep list focus':'navigation.retained','Top ↑ then ↓':'navigation.screenUp navigation.returned','Grab cursor':'navigation.feedback','Drag':'drag.drag','Drag undo and redo':'drag.undo drag.redo','Escape':'drag.escape','Capture loss rollback':'capture.valid capture.rollback','Simulated blur rollback':'blur.safe','Touch cancel rollback':'touch.safe','Two release orders with history':'owner.valid owner.correct owner.history other.valid other.correct other.history','Native title history':'text.undo text.redo','Camera independence':'camera.cameraUndo','Room limits':'camera.bounds'}
checks.update({'Repeated Right moves':'repeat.repeat','One undo for a hold':'repeat.grouped','Title caret isolation':'repeat.caret'})
for k,m,a in plan:
 f=out/f'{k}-{m.split("-")[-1]}-{a}.html'
 meta=matches(f)
 assert (meta['model'],meta['arm'],meta['hint'])==(m,a,'' if a=='control' else get(root/'revised.txt').strip())
 row=dict(model=m,run=k[-1],arm=a,sha256=meta['output'])
 for key in ('input_tokens','cached_input_tokens','output_tokens'):row[key]=sum(x[key] for x in meta['usage'])
 for metric,keys in checks.items():
  flags=[]
  for key in keys.split():
   suffix,prop=key.split('.')
   data=read(f.with_suffix('.'+suffix))
   assert not data.get('errors') and not data.get('issue'),(f,key)
   flags.append(data[prop])
  row[metric]=int(all(flags))
 for w in (390,600,1280):
  layout=read(f.with_suffix('.layout'+str(w)))
  for view in ('top','perspective'):
   if layout[view]['overflow'] or layout[view]['cut'] or layout[view]['warnings']:print(f.name,w,view,layout[view]['warnings'],layout[view]['cut'],layout[view]['overflow'])
 rows.append(row)
with open('results.csv','w',encoding='utf-8-sig',newline='') as h:
 writer=csv.DictWriter(h,fieldnames=list(rows[0]))
 writer.writeheader()
 writer.writerows(rows)
def totals(key):return [sum(r[key] for r in rows if r['arm']==arm) for arm in ['control','nudge']]
table='| Passed | Without | With |\n|---|---:|---:|\n'+'\n'.join('| '+k+' | %s/4 | %s/4 |'%tuple(totals(k)) for k in checks)
print(table)
live=read(root/'live.json')
assert len(live)==16 and not any('issue' in x for x in live)
print('Live right',sum(r['right'] for r in live),'overflow',sum(r['scroll'] for r in live))
note="""# Bayline 113

Try Review.html before looking at results.csv or the filenames in outputs. Submit requires the local review hub at http://127.0.0.1:48731/114/Review. Each browser assigns its own sides.

"""+get(root/'protocol.md')+"""

## Results in Edge

"""+table+"""

"""+get(root/'notes.md')+"""
## Scope

The prompt exposed a topic combination missing in 2.17.15. This study tested the corrected 2.17.16 with local automatic routing and hosted inline injection. The prompt is a development case. Tests for holding an arrow and isolating title selection were added after the original freeze and are exploratory. One hold consisted of keydown, six more keydowns and keyup. A single undo must restore the original coordinates. Replacing the penultimate letter with Shift+Left should leave the equipment position untouched.

The two-finger logger initially shadowed a page drawing function, and one app listed dimensions ahead of X and Z. Affected measurements were repeated using a dedicated logger name and explicit axes. The earlier records remain in the archive. No apps were edited or regenerated for quality. QA ballots used an isolated test database. The study scripts depend on sibling research utilities. The gallery embeds the builds with interruption controls.
"""
Path('README.md').write_text(note,encoding='utf8')
with zipfile.ZipFile('Bayline-113.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in [*root.glob('*.py'),*root.glob('*.js'),*root.glob('*.txt'),*root.glob('*.md'),*root.glob('UX*.zip'),*root.glob('*.csv'),root/'freeze.json',root/'Review.html',root/'fix/route.py',root/'fix/library.json',*[root/(n+'.log') for n in ['install','unit','coverage']],*out.glob('stage*')]:
  if f.suffix not in ('.attempt','.html','.json') or f.name in ('Review.html','freeze.json','library.json'):z.write(f,f.relative_to(root))
with zipfile.ZipFile('Bayline-113.zip') as z:assert not z.testzip()

