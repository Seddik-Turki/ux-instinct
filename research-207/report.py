from branch import *
import csv,math
rows=[]
labels={'released':'Key released before drag','overlap':'Key released during drag','repeat':'Repeat during drag','cancel':'Escape after keyup','repeatcancel':'Repeat during drag then Escape','releaseonly':'Drop before keyup','late':'Repeat after drop','latecancel':'Repeat after Escape and release'}
for f in sorted(out.glob('show*.html')):
 for mode in labels:
  d=read(base/(f.stem+'.'+mode))
  assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors']
  assert d['picked']
  late=mode in ['late','latecancel','releaseonly']
  sequence=['keydown']*4
  if mode=='released':sequence+=['keyup','pointerdown','pointerup']
  elif late:sequence+=['pointerdown','pointerup']+(['keydown'] if mode!='releaseonly' else [])+['keyup']
  else:sequence+=['pointerdown']+(['keydown'] if mode.startswith('repeat') else [])+['keyup','pointerup']
  assert sequence==[r[0] for r in d['events']] and all(trusted and repeat==(i>0 and kind=='keydown') for i,(kind,repeat,trusted) in enumerate(d['events'])),(f,mode,d['events'])
  x,y=(d['extra'],d['keyUp']) if late else (d['preview'],d['extra'])
  distance=round(100*math.dist(x[1],y[1]),2)
  assert d['quiet']==(x==y and d['extra']==d['keyUp'])
  rows.append(dict(app=f.stem,arm=f.stem.split('-')[-1],mode=mode,cabinetDriftCm=distance,workbenchChanged=x[0]!=y[0],quiet=d['quiet'],clean=d['clean'],history=d['history'],passed=d['pass'],saved=d['saved']))
for f in sorted(out.glob('show*.html')):
 for mode in ['retarget','fresh']:
  d=read(base/(f.stem+'.'+mode))
  assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors']
  events=d['events']
  expected=['keydown']*4+(['keyup'] if mode=='fresh' else [])+['pointerdown','pointerup','keydown','keyup','keydown','keyup']
  assert [t[0] for t in events]==expected and all(t[2] for t in events)
  assert events[-4][1]==(mode=='retarget') and not events[-2][1]
  assert d['picked'] and change(d['keyUp'],d['end'],1)
  distance=round(100*math.dist(d['preview'][1],d['extra'][1]),2)
  rows.append(dict(app=f.stem,arm=f.stem.split('-')[-1],mode=mode,cabinetDriftCm=distance,workbenchChanged=False,quiet=d['quiet'],clean=d['clean'],history=d['history'],passed=d['pass'],saved=d['saved']))
assert len(rows)==80
with open('results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
lines=['| Scenario | Still without | Still assisted | Full without | Full assisted |','|---|---:|---:|---:|---:|']
for k,t in labels.items():
 vals=[sum(r[m] for r in rows if r['arm']==a and r['mode']==k) for m in ['quiet','passed'] for a in ['control','nudge']]
 lines.append('| '+t+' | '+' | '.join(str(n)+'/4' for n in vals)+' |')
for k in ['retarget','fresh']:
 vals=[sum(r[m] for r in rows if r['arm']==a and r['mode']==k) for m in ['clean','passed'] for a in ['control','nudge']]
 print(k,vals)
print(*lines,sep='\n')
if 'partial' not in sys.argv:
 assert len(read(base/'sequence.json'))==2992
 panels=read(base/'liveReview.json')
 assert len(panels)==16 and all(t.get('match') for t in panels)
 Path('README.md').write_text('# Joinery · Held key during a drag\n\n[Interactive A/B](http://127.0.0.1:48731/207/Review) · [Measurements](results.csv)\n\n'+get(base/'notes.md')+'\n\n'+'\n'.join(lines),encoding='utf8')
