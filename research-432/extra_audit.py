from audit import *
rows=[]
for n in cfg:
 for m in ['undo','essay','refocus']:
  path=dest/(n+'.'+m+'.json')
  if not path.exists():continue
  z=read(path)
  assert z['source']==matches(out/(n+'.html'))['output'] and not z['errors']
  for k in modes['undo']:assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==z[k]['sha']
  a,b,c,d=[z[k] for k in modes['undo']]
  assert all('83.' in field for field in a['values'][:2]) and all('71.' in field for field in z['edition']['values'][:2])
  restored=b['values'][:2]==z['edition']['values'][:2]
  undo=restored and a['values'][:2]==c['values'][:2]
  rows.append(dict(app=n,mode=m,restored=restored,undo=undo,redo=undo and d['values'][:2]==b['values'][:2],focus=c.get('active',''),chat='unavailable' if cfg[n].get('noChat') else all(t['sent']==1 and t['values'][2]=='Review 94.' for t in (a,b,c,d)),pose=all(same(t['angles'],a['angles']) for t in (b,c,d))))
with open('extra.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for r in rows:print(*r.values())

