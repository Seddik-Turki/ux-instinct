from common import *
from exercise import cfg
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
tests={'Undo and redo notes with existing draft':'journey.undone journey.redone','Both edits after saving notes':'journey.retained','Both edits after increasing quantity':'journey.scaleKept','Switch jobs and return':'journey.other journey.back','Both changes on reopen':'journey.reopen','Notes across tabs':'cross.recipe','Draft across tabs':'cross.draft','Both across tabs':'cross.both','Offline send delivered once':'queue.count','New unsent text survives reconnect and reopen':'queue.protected','Keyboard history in both fields':'history.all','Browser history in both fields':'native.all','Empty notes history leaves chat alone':'empty.empty','Tab forward and back':'traverse.both','Keep IME preedit local':'ime.messagePrivate'}
tests['Quantity arrows and draft']='movement.scaled movement.restored movement.ArrowUpFocused movement.ArrowDownFocused'
tests['Combined behavior']='movement.scaled movement.restored movement.ArrowUpFocused movement.ArrowDownFocused history.all native.all cross.both queue.protected queue.count'
tests['Combined including pointer access']=tests['Combined behavior']
rows=[]
for k,m,a in plan:
 f=out/f"{k}-{m.split('-')[-1]}-{a}.html"
 meta=matches(f)
 assert meta['model']==m and meta['arm']==a and meta['hint']==('' if a=='control' else get(root/'revised.txt').strip())
 row=dict(run=k[-1],model=m,arm=a,sha256=meta['output'],editor='dialog' if cfg[f.stem].get('modal') else 'inline')
 if cfg[f.stem].get('startupError'):
  row['editor']='startup failure'
  for label in tests:row[label]=0 if label.startswith('Combined') else ''
  rows.append(row)
  continue
 for label,test in tests.items():
  vals=[]
  for key in test.split():
   suffix,prop=key.split('.')
   if row['editor']=='dialog' and suffix not in ('journey','queue','cross','movement'):
    vals=None
    break
   d=read(f.with_suffix('.'+suffix))
   assert not d.get('issue') and not d.get('errors'),(f,key,d.get('issue'),d.get('errors'))
   vals.append(d[prop]==1)
  row[label]=int(all(vals)) if vals else (0 if label.startswith('Combined') else '')
 hit=read(f.with_suffix('.hitDraft'))['1280']
 assert 'center' in hit
 row['Combined including pointer access']*=int(hit['center'] and not read(f.with_suffix('.queue')).get('keyboardFallback'))
 rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| Test | Without | With |','|---|---:|---:|']
for label in tests:
 cells=[]
 for a in ['control','nudge']:
  vals=[r[label] for r in rows if r['arm']==a and r[label]!='']
  cells.append(str(sum(vals))+'/'+str(len(vals)) if vals else 'N/A')
 table.append('| '+label+' | '+' | '.join(cells)+' |')
table.insert(2,'| App started | '+' | '.join(str(sum(r['editor']!='startup failure' for r in rows if r['arm']==a))+'/4' for a in ['control','nudge'])+' |')
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
live=read(root/'liveReview.json')
assert len(live)==16 and len(read(root/'sequence.json'))==384
print('Live', {k:sum(bool(r.get(k)) for r in live) for k in ['typed','methodFirst','redo','fresh','method','draft','overflow','issue']})
Path('README.md').write_text("""# Inkroom · Print jobs

[Open blind A/B review](http://127.0.0.1:48731/128/Review). Rate design before opening the recorded tests. Select Two open tabs, Job editing, Offline send, Keyboard undo, Browser undo or Quantity arrows. Submit stores the ballot locally. Standalone files have no review inbox.

"""+get(root/'protocol.md')+'\n\n'+'\n'.join(table)+"""

## What happened

The hook returned guidance about independent editing, queue delivery, persistence and native numeric inputs. The local harness supplied that text inline for the four assisted builds. This tests routing and generated behavior. It does not test whether a hosted client discovers installed skills. The original prompt and both arms were frozen before generation.

History requires undoing notes first after typing in chat, undoing chat and redoing both in the same order. Each step checks both fields and focus. The startup failure counts against combined success and is excluded from individual behavior rates. Modal-only editors are excluded from simultaneous tests and cannot demonstrate the combined endpoint. Arrow checks require the price to change with Up and revert with Down while chat and focus stay intact. They do not certify accounting accuracy. Reopen in the gallery restores isolated simulated storage. The two-tab recordings use real browser tabs on the original standalone files.

"""+get(root/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Inkroom-128.zip','w',8) as z:
 for f in [*root.glob('*.py'),*root.glob('*.js'),*root.glob('*.txt'),*root.glob('*.md'),root/'results.csv',root/'startup.json',root/'before-route.json',root/'freeze.json',root/'selectors.json',*root.glob('*.html'),*root.glob('*.png'),root/'sequence.json',*root.glob('live*.json'),*out.glob('show*'),archive]:
  if f.parent==out and f.suffix in ['.attempt','.json']:continue
  z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Inkroom-128.zip').testzip()







