from common import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
metrics={'Keyboard undo notes first':'history.step0','Keyboard undo and redo both':'history.all','Browser command undo and redo both':'native.all','Switch away and back':'recover.switch recover.separate','Reopen notes and draft':'recover.notes recover.draft','Both changes across tabs':'cross.both','One copy after reconnect':'send.once','Sent once and composer empty on reopen':'send.durable','Latest unsent draft survives reconnect':'queued.protected','Exclude provisional composition':'ime.notesPrivate ime.messagePrivate','Confirm and undo composition':'ime.notesConfirmed ime.messageConfirmed ime.notesUndo ime.messageUndo'}
rows=[]
for k,m,a in plan:
 f=out/f"{k}-{m.split('-')[-1]}-{a}.html"
 meta=matches(f)
 assert meta['model']==m and meta['arm']==a and meta['hint']==('' if a=='control' else get(root/'revised.txt').strip())
 row=dict(run=k[-1],model=m,arm=a,sha256=meta['output'])
 for label,test in metrics.items():
  values=[]
  for key in test.split():
   suffix,prop=key.split('.')
   data=read(f.with_suffix('.'+suffix))
   assert not data.get('issue') and not data.get('errors'),(f,key,data.get('issue'),data.get('errors'))
   values.append(data[prop])
  row[label]=int(all(values))
 rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| Test | No skill | Revised |','|---|---:|---:|']
for key in metrics:
 table.append('| '+key+' | '+' | '.join(str(sum(r[key] for r in rows if r['arm']==a))+'/4' for a in ['control','nudge'])+' |')
print(*table,sep='\n')
live=read(root/'live.json')
assert len(live)==16
print('Live panels', {k:sum(bool(r.get(k)) for r in live) for k in ['typed','notesFirst','redo','fresh','notes','draft','overflow','issue']})
Path('README.md').write_text("""# Folklore · Notes and messages

[Open blind comparison](http://127.0.0.1:48731/119/Review). Judge design before opening the task. Submit stores the ballot on this machine. The standalone gallery runs without the inbox.

"""+get(root/'protocol.md')+'\n\n'+'\n'.join(table)+"""

Each score is one run on each original, unedited app in offline Edge. No output retries or additional design skill. Local automatic routing generated the inline context for hosted runs. Each pair uses the same synthetic brief. Eight builds on one development brief are not a general population sample.

Keyboard tests send Ctrl+Z and Ctrl+Shift+Z. Browser command tests dispatch the browser's Undo and Redo commands via CDP without the shortcut. Every step must preserve focus and both expected field values. The two-tab test edits notes in one tab, edits chat in the other, closes both and opens a fresh tab. The queued test sends while offline, replaces the composer with another draft and reconnects twice. It checks for one copy of the original, zero copies of the new draft and an intact unsent draft on reopen. Composition checks use Japanese text with CDP. Provisional text must stay out of localStorage. Confirmed text must appear in the appropriate control and storage and undo correctly.

## Preview limitations

The live gallery uses simulated localStorage per panel. One app creates its own nested textarea documents by calling contentDocument. The opaque preview sandbox does not permit this access. The isolated preview adapter in bridge.js sends field state and edit commands through source-checked messages while leaving native textareas in separate frames. The original standalone app is used for scoring. The adapter is limited to the preview and can change event timing. Timings, browser context and keyboard behavior can differ from a physical device. The reproduction scripts depend on the original workspace. No user submissions are included.

"""+get(root/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Folklore-119.zip','w',8) as z:
 for f in [*root.glob('*.py'),*root.glob('*.js'),*root.glob('*.txt'),*root.glob('*.md'),root/'results.csv',root/'freeze.json',root/'selectors.json',root/'Review.html',root/'live.json',*out.glob('show*'),archive]:
  if f.parent==out and f.suffix in ['.attempt','.json']:continue
  z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Folklore-119.zip').testzip()
