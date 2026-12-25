from results import *
rows=[]
partial='--partial' in sys.argv
for f in sorted(out.glob('*.html')):
 name=f.stem
 if partial and not f.with_suffix('.repeat').exists():continue
 meta=matches(f)
 r=dict(name=name,model=meta['model'],arm=meta['arm'],source=meta['output'])
 for k in ['chat','note']:
  src=root/'conflicts'/(name+'.'+k+'.json')
  d=read(src)
  assert d['source']==meta['output'] and not d.get('issue') and not d['errors'],(name,k,d.get('issue'))
  s=read(src.with_suffix('.choice'))
  assert s['source']==d['source'] and s['seed']==sha(src.read_bytes()) and not s.get('issue') and not s['errors'],(name,k,s.get('issue'))
  r[k+'Setup']=d['setup']
  r[k+'Both']=all(d['stored'])
  r[k+'Picked']=s['chosen']
  r[k+'Recovered']=s['ok'] and d['setup']
  if k=='note':r['firstReopen']=bool(s['steps'][0].get('exact'))
  if r[k+'Recovered']:
   assert all(d['stored']) and len(s['steps'])==(2 if k=='note' else 1)
   x=s['start']
   for step in s['steps']:
    assert step['before']==x and {x,step['selected']}=={prefix+d['initial'] for prefix in ['Hazel 527 ','Birch 416 ']}
    x=step['selected']
    if k=='note':assert step['reopen']==x
    else:assert step['copies']==1 and not step['wrong']
 for k in scenes:
  d=trial(name,k)
  assert d['setup'],(name,k)
  r[k]=d['ok' if k in ['offline','peer'] else 'pass']
  if k=='peer':r['history']=d['undo'] and d['redo']
  if k=='focus':r['immediate']=d['typedOK']
 fits=[read(f.with_suffix('.'+str(w))) for w in [320,390,600,768,1280]]
 assert all(t['source']==meta['output'] and not t['errors'] for t in fits)
 for k in ['hits','overflow']:r[k]=sum(bool(t['layout'][k]) for t in fits)
 rows.append(r)
for arm in ['control','nudge']:
 g=[r for r in rows if r['arm']==arm]
 if g:print(arm,len(g),{k:sum(r[k] for r in g) for k in list(g[0])[4:]})
if not partial:
 assert len(rows)==len({r['source'] for r in rows})==8
 with open('summary.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
