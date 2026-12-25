from common import *
from exercise import cfg
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
tests={'Undo and redo method with existing draft':'journey.undone journey.redone','Both edits after saving method':'journey.retained','Both edits after increasing yield':'journey.scaleKept','Switch recipes and return':'journey.other journey.back','Both changes on reopen':'journey.reopen','Method across tabs':'cross.recipe','Draft across tabs':'cross.draft','Both across tabs':'cross.both','Offline send delivered once':'queue.count','New unsent text survives reconnect and reopen':'queue.protected','Keyboard history in both fields':'history.all','Browser history in both fields':'native.all','Empty method history leaves chat alone':'empty.empty','Tab forward and back':'traverse.both','Keep IME preedit local':'ime.messagePrivate'}
tests['Quantity arrows and draft']='movement.scaled movement.restored movement.ArrowUpFocused movement.ArrowDownFocused'
tests['Combined behavior']='movement.scaled movement.restored movement.ArrowUpFocused movement.ArrowDownFocused history.all native.all cross.both queue.protected queue.count'
rows=[]
for k,m,a in plan:
 f=out/f"{k}-{m.split('-')[-1]}-{a}.html"
 meta=matches(f)
 assert meta['model']==m and meta['arm']==a and meta['hint']==('' if a=='control' else get(root/'revised.txt').strip())
 row=dict(run=k[-1],model=m,arm=a,sha256=meta['output'],editor='dialog' if cfg[f.stem].get('modal') else 'inline')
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
  row[label]=int(all(vals)) if vals else (0 if label=='Combined behavior' else '')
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
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
live=read(root/'liveReview.json')
assert len(live)==16 and len(read(root/'sequence.json'))==384
print('Live', {k:sum(bool(r.get(k)) for r in live) for k in ['typed','methodFirst','redo','fresh','method','draft','overflow','issue']})
Path('README.md').write_text("""# Culture Club · Recipe notebook

[Open blind A/B review](http://127.0.0.1:48731/126/Review). Rate design before opening the recorded tests. Select Two open tabs, Recipe editing Offline send, Keyboard undo, Browser undo or Quantity arrows. Submit stores the ballot locally. Standalone files have no review inbox.

"""+get(root/'protocol.md')+'\n\n'+'\n'.join(table)+"""

## What happened

The 2.17.22 automatic hook now selected field history guidance alongside draft recovery and queue handling. The four controls are historical builds from study 122. All four new builds received the local hook output inline. This retest measures the combined effect of the revised guidance and generation variability. It does not isolate the effect of the wording.

Some apps put recipe editing in a modal dialog. In those builds chat is unavailable during editing. Simultaneous history, Tab traversal and auxiliary IME results are excluded there. See the denominators. In all apps the common sequence starts with a chat draft, edits the recipe, undoes and redoes the method, saves, increases yield, switches recipes, returns and reopens. Yield success requires a visible quantity and ingredient list change and both texts preserved. It does not certify the arithmetic of every quantity. The cross-tab probe saves a method in the first tab and writes a draft in a previously opened second tab. It closes both, opens another and checks each field. Offline sending is tested with a new draft after Send and two reconnects.

The recorded tests summarize offline runs in Edge. All new builds used nested editors with srcdoc. No editor replacement was needed. The gallery accepted two individually checked empty editor containers in one build while retaining the opaque sandbox and external resource restrictions. Use the two history recordings to compare unmodified applications. Live frames have isolated simulated storage, so they are unsuitable for measuring multi-tab coordination. The archive contains unedited generated apps and synthetic measurements. Reproduction scripts use neighboring research folders in the original workspace. No votes or user data are included.

"""+get(root/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Culture-126.zip','w',8) as z:
 for f in [*root.glob('*.py'),*root.glob('*.js'),*root.glob('*.txt'),*root.glob('*.md'),root/'results.csv',root/'original-live.json',root/'freeze.json',root/'selectors.json',*root.glob('*.html'),*root.glob('*.png'),root/'sequence.json',*root.glob('live*.json'),*out.glob('show*'),archive]:
  if f.parent==out and f.suffix in ['.attempt','.json']:continue
  z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Culture-126.zip').testzip()






