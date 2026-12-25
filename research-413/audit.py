from trials import *
def audit(n,m):
 path=data/(n+'.'+m+'.json')
 r=read(path)
 assert not r['errors'] and r['source']==matches(out/(n+'.html'))['output']
 for k in modes[m]:
  assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==r[k]['sha']
 assert all(t in s for t,s in zip(['Steel clamp.','Check clearance.','Test the shade.'],r['start']['values']))
 events=r['cancel']['events']
 assert all(e[1] and e[3]=='touch' for e in events)
 down=[e for e in events if e[0]=='pointerdown']
 assert len(down)==1+(m=='double') and down[0][-1]
 ids={e[2] for e in down}
 assert len(ids)==len(down)
 if m=='double':assert not down[1][-1]
 a={k:r[k]['angles'] for k in modes[m]}
 moved=abs(a['drag'][1]-a['start'][1])>2
 stopped=all(same(a['start'],a[k]) for k in ['cancel','reload'])
 prior=r['move' if m=='double' else 'drag']['events']
 interrupted=any(e[0] in ('pointercancel','pointerup') for e in prior)
 canceled=ids=={e[2] for e in events if e[0]=='pointercancel'}
 edits=[r[k]['values'] for k in modes[m]]
 row=dict(app=n,mode=m,moved=moved,earlyEnd=interrupted,cancelled=canceled,restore=stopped and moved,notes=all(v[:2]==edits[0][:2] for v in edits),draft=all(v[2]==edits[0][2] for v in edits))
 if m=='double':
  changes=[e for e in prior[len(r['second']['events']):] if e[0]=='pointermove']
  row.update(secondOnly=bool(changes) and all(e[2]==down[1][2] for e in changes),stable=all(same(a[k],a['drag']) or same(a[k],a['start']) for k in ['second','move']),lowerDelta=a['move'][0]-a['drag'][0],upperDelta=a['move'][1]-a['drag'][1])
 return row
if __name__=='__main__':
 rows=[audit(n,m) for n in cfg for m in modes if (data/(n+'.'+m+'.json')).exists()]
 for r in rows:print(*r.values())
 if len(rows)==16:
  with open('results.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[-1]);w.writeheader();w.writerows(rows)
