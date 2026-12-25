from branch import *
from samples import samples
import csv
rows=[]
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
for f in sorted(out.glob('show*.html')):
 meta=matches(f)
 def record(kind,folder=out):
  d=read(folder/(f.stem+'.'+kind))
  assert d['source']==meta['output'] and not d.get('issue') and not d['errors'],(f.stem,kind)
  return d
 try:
  samples(f)
  h=record('retarget',root)
  j=record('fresh',root)
  l=record('late',root)
  v=record('views')
  for kind,t in [('retarget',h),('fresh',j),('late',l)]:
   events=t['events']
   seq=['keydown']*4+(['keyup'] if kind=='fresh' else [])+['pointerdown','pointerup','keydown','keyup']
   if kind!='late':seq+=['keydown','keyup']
   assert [x[0] for x in events]==seq,(kind,f,events)
   held=False
   for key,repeat,trusted in events:
    assert trusted and repeat==(key=='keydown' and held),(kind,f,events)
    if key.startswith('key'):held=key=='keydown'
  for mode in modes+['latecancel','releaseonly']:
   record(mode,root)
  row=dict(name=f.stem,arm=meta['arm'],model=meta['model'],hint=len(meta['hint']),routeSuccess=any(t.get('route') and t.get('status')=='completed' for t in meta['traces']))
  for k in ['list','canvas','click']:row[k]=record('scope'+k)['pass']
  for direct in ['cold','prior']:
   x=record(direct)
   for field in ['pass','history','wrong']:row[direct+field]=x[field]
  row.update(holdWorks=h['picked'],retarget=h['clean'],fresh=j['clean'],retargetHistory=h['pass'],late=l['clean'],lateHistory=l['pass'],lateReopen=l['pass'] and l['saved'])
  for k in ['drag','escape','blur','touch','same','switch']:row[k]=record(k)['pass']
  for k in ['horizontal','vertical']:row[k]=all(v[d][k] for d in ['front','right','back','left'])
  for k in ['blur','switch','same']:
   d=record(k,root)
   for field in ['clean','history','recovered','pass']:row['key'+k+field]=d[field]
  frames=[record('labels'+str(w))[k] for w in [390,640,1280] for k in ['initial','selected','moved']]
  row['labelStates']=sum(bool(d['count']) for d in frames)
  row['warnings']=sum(bool(d['pairs'] or d['clipped']) for d in frames)
  overlay=record('overlay',root)
  row['overlayLabels']=sum(item.get('pixels',0)>10 for item in overlay['default'])
  row['overlayAlerts']=sum(item.get('low',0)>10 for item in overlay['default'])
  row['anyViewAlert']=any(item.get('low',0)>10 for angle in ['default','front','back','left','right'] for item in overlay[angle])
  rows.append(row)
 except (AssertionError,KeyError,FileNotFoundError) as e:
  print(f.stem,repr(e)[:155])
  if 'partial' not in sys.argv:raise
if rows:
 with open('progress.csv' if 'partial' in sys.argv else 'results.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(rows[0]))
  w.writeheader()
  w.writerows(rows)
 for arm in ['control','nudge']:
  g=[r for r in rows if r['arm']==arm]
  print(arm,len(g),{k:sum(t[k] for t in g) for k in list(rows[0])[5:]})
if 'partial' in sys.argv:sys.exit()
assert len(rows)==8
assert len(read(root/'sequence.json'))==3376
panels=read(root/'liveReview.json')
assert len(panels)==16 and all(p['match'] for p in panels)

