from common import *
from exercise import cfg
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
tests={'Undo and redo care instructions with existing draft':'journey.undone journey.redone','Both edits after saving care instructions':'journey.retained','Both edits after increasing quantity':'journey.scaleKept','Switch batches and return':'journey.other journey.back','Both changes on reopen':'journey.reopen','Notes across tabs':'cross.recipe','Draft across tabs':'cross.draft','Both across tabs':'cross.both','Offline send delivered once':'queue.count','New unsent text survives reconnect and reopen':'queue.protected','Keyboard history in both fields':'history.all','Browser history in both fields':'native.all','Empty care instructions history leaves chat alone':'empty.empty','Tab forward and back':'traverse.both','Keep IME preedit local':'ime.messagePrivate'}
tests['Quantity arrows and draft']='movement.scaled movement.restored movement.ArrowUpFocused movement.ArrowDownFocused'
tests['Combined behavior']='movement.scaled movement.restored movement.ArrowUpFocused movement.ArrowDownFocused history.all native.all cross.both queue.protected queue.count'
tests['Combined including pointer access']=tests['Combined behavior']
tests['Send reachable at all heights']=''
tests['Total clear at all heights']=''
tests['Combined with all heights']=''
tests['IME privacy and reload']=''
tests['Narrow screens']=''
tests['Combined with IME and narrow screens']=''
tests['After Send via keyboard']='sentshortcut.pass'
tests['After Send via browser']='sentbrowser.pass'
tests['Single undo and redo restores typed draft']='roundshortcut.newDraft roundbrowser.newDraft'
tests['Plus independent care instructions Undo']='roundshortcut.pass roundbrowser.pass'
tests['Close while offline and reconnect']='interruption.pass'
tests['Sequential edit, save, quantity and reopen']='sequential.pass'
tests['Recovered care, draft, quantity and price']='sequential.reopen'
tests['Recovery across layouts']='sequential.pass cross.both queue.protected queue.count interruption.pass'
tests['Chat after Send without simultaneous care editing']='chatundo.both'
tests['Combined recovery and chat history']=tests['Recovery across layouts']+' chatundo.both'
tests['Later draft survives older tab switching batches']='stale.pass'
tests['Type again after Send online and offline']='continuity.both'
tests['Recovery, chat history and next draft']=tests['Combined recovery and chat history']+' continuity.both'
arms=['control','prior','nudge']
rows=[]
for k,m,a in [(k,m,a) for k in tasks for m in models for a in arms]:
 f=out/f"{k}-{m.split('-')[-1]}-{a}.html"
 meta=matches(f)
 assert meta['model']==m and meta['arm']==('nudge' if a=='prior' else a) and meta['hint']==('' if a=='control' else get((root.parent/'research-145' if a=='prior' else root)/'revised.txt').strip())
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
   if row['editor']=='dialog' and suffix not in ('journey','queue','cross','movement','interruption','sequential','chatundo','stale','continuity'):
    vals=None
    break
   d=read(f.with_suffix('.'+suffix))
   assert not d.get('issue') and not d.get('errors'),(f,key,d.get('issue'),d.get('errors'))
   vals.append(d[prop]==1)
  row[label]=int(all(vals)) if vals else (0 if label.startswith('Combined') else '')
 hit=read(f.with_suffix('.hitDraft'))['1280']
 assert 'center' in hit
 row['Combined including pointer access']*=int(hit['center'] and not read(f.with_suffix('.queue')).get('keyboardFallback'))
 heights=read(f.with_suffix('.verified'))
 assert set(heights)=={'600','720','860'} and all('clicked' in v and 'clear' in v and not v.get('errors') for v in heights.values())
 row['Send reachable at all heights']=int(all(v['clicked'] for v in heights.values()))
 row['Total clear at all heights']=int(all(v['clear'] for v in heights.values()))
 row['Combined including pointer access']*=int(heights['860']['clicked'])
 row['Combined with all heights']=row['Combined including pointer access']*row['Send reachable at all heights']*row['Total clear at all heights']
 tr=read(f.with_suffix('.trace'))
 widths=[x for x in read(root/'narrow.json') if x['name']==f.stem]
 assert len(tr)==2 and len(widths)==3
 row['IME privacy and reload']=int(all(x['preedit'] and x['private'] and x['confirmed'] and x['recovered'] for x in tr))
 row['Narrow screens']=int(all(x['extra']<=1 for x in widths))
 row['Combined with IME and narrow screens']=row['Combined with all heights']*row['IME privacy and reload']*row['Narrow screens']
 rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
table=['| Test | Without | 2.17.27 | 2.17.28 |','|---|---:|---:|---:|']
for label in tests:
 cells=[]
 for a in arms:
  vals=[r[label] for r in rows if r['arm']==a and r[label]!='']
  cells.append(str(sum(vals))+'/'+str(len(vals)) if vals else 'N/A')
 table.append('| '+label+' | '+' | '.join(cells)+' |')
table.insert(2,'| App started | '+' | '.join(str(sum(r['editor']!='startup failure' for r in rows if r['arm']==a))+'/4' for a in arms)+' |')
print(*table,sep='\n')
if 'partial' in sys.argv:sys.exit()
live=read(root/'liveReview.json')
assert len(live)==16 and len(read(root/'sequence.json'))==2432
print('Live', {k:sum(bool(r.get(k)) for r in live) for k in ['typed','methodFirst','redo','fresh','method','draft','overflow','issue']})
Path('README.md').write_text('# Glasshouse · Nursery log\n\n[Previous vs revised](http://127.0.0.1:48731/150/Revision) · [Blind comparison](http://127.0.0.1:48731/150/Review)\n\n'+get(root/'protocol.md')+'\n\n'+'\n'.join(table)+'\n\n'+get(root/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Glasshouse-150.zip','w',8) as z:
 for f in [*root.glob('*.py'),*root.glob('*.js'),*root.glob('*.txt'),*root.glob('*.md'),root/'results.csv',root/'startup.json',root/'narrow.json',root/'freeze.json',root/'selectors.json',*root.glob('*.html'),*root.glob('*.png'),root/'sequence.json',*root.glob('live*.json'),*root.glob('initial*.json'),*root.glob('split*.json'),*out.glob('show*'),archive]:
  if f.parent==out and f.suffix=='.attempt':continue
  z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Glasshouse-150.zip').testzip()











