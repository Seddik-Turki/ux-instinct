from common import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
rows=[]
checks={'List → Right':'navigation.moved','Tab → Right':'tab.onlyDrum','Tab → Enter → Right':'enter.onlyDrum','Canvas → Right':'canvasKeys.rightOnly','List nudge undo and redo':'navigation.undo navigation.redo','Keep list focus':'navigation.retained','Top ↑ then ↓':'navigation.screenUp navigation.returned','Grab cursor':'navigation.feedback','Drag':'drag.drag','Drag undo and redo':'drag.undo drag.redo','Escape':'drag.escape','Capture loss rollback':'capture.valid capture.rollback','Simulated blur rollback':'blur.safe','Touch cancel rollback':'touch.safe','Two release orders with history':'owner.valid owner.correct owner.history other.valid other.correct other.history','Native show name history':'text.undo text.redo','Camera independence':'camera.cameraUndo','Stage limits':'camera.bounds'}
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
   assert not layout[view]['overflow'] and not layout[view]['cut']
 rows.append(row)
with open('results.csv','w',encoding='utf-8-sig',newline='') as h:
 writer=csv.DictWriter(h,fieldnames=list(rows[0]))
 writer.writeheader()
 writer.writerows(rows)
def totals(key):return [sum(r[key] for r in rows if r['arm']==arm) for arm in ['control','nudge']]
table='| Passed | Without | With |\n|---|---:|---:|\n'+'\n'.join('| '+k+' | %s/4 | %s/4 |'%tuple(totals(k)) for k in checks)
print(table)
live=read(root/'live.json')
assert len(live)==16 and all(x['right'] and not x['scroll'] for x in live)
note="""# Soundcheck 113

Try Review.html before looking at results.csv or the filenames in outputs. Submit requires the local review hub at http://127.0.0.1:48731/113/Review. Each browser assigns its own sides.

"""+get(root/'protocol.md')+"""

## Results in Edge

"""+table+"""

Both Astra baselines needed Enter after tabbing to the drum row. Both Sol baselines moved immediately. Every build moved after clicking the row. All 16 live panels (desktop Both and phone Solo) repeated the click and Right test without horizontal overflow. The clearest difference was recovery after movement. The tests checked displayed coordinates and the direction of the blue pixels for Top view.

## Text review

Across 48 initial layouts (three widths, two views, eight apps), the detector found no horizontal page overflow or out-of-bounds text. Its warnings included visually hidden labels and adjacent desktop title line boxes with clear visible separation. One baseline heading had tight letter spacing. The detector estimates ink and cannot establish readability. An exploratory 600 px test also moved drums onto the keyboard with arrows. See *.cluster.jpg for the resulting labels. The instruments themselves can obscure one another.

## Limits

One repeated prompt, four matched pairs. Scores measure behavior, not visual preference or other apps. No new human votes are included. The skill's automatic hook output was computed locally and supplied inline to hosted runs. This does not test model discovery. No additional design skill. The package is a candidate with isolated installation checks, no change to live settings. Study scripts depend on sibling research utilities in the original workspace. The gallery embeds the builds with interruption controls. Raw measurements and screenshots support offline review. Initial failed row locator for a numeric prefix retained as .initialNavigation, then remeasured with the corrected locator. No build replaced.
"""
Path('README.md').write_text(note,encoding='utf8')
with zipfile.ZipFile('Soundcheck-113.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in [*root.glob('*.py'),*root.glob('*.js'),*root.glob('*.txt'),*root.glob('*.md'),*root.glob('UX*.zip'),*root.glob('*.csv'),root/'freeze.json',root/'Review.html',root/'fix/route.py',root/'fix/library.json',*[root/(n+'.log') for n in ['install','unit','coverage']],*out.glob('stage*')]:
  if f.suffix not in ('.attempt','.html','.json') or f.name in ('Review.html','freeze.json','library.json'):z.write(f,f.relative_to(root))
with zipfile.ZipFile('Soundcheck-113.zip') as z:assert not z.testzip()

