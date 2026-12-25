from harness import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
assert len(set(sign()['prompts'].values()))==1
rows=[]
extras=[]
for f in sorted(out.glob('*.html')):
 meta=matches(f)
 base=dict(run=f.stem[5],model=meta['model'],condition=meta['arm'])
 d=f.with_suffix('.other')
 if d.exists():
  z=read(d)
  a=z['stale'];b=z['fault']=read(f.with_suffix('.fault'))['fault'] if f.with_suffix('.fault').exists() else {}
  extras.append(dict(**base,shared=a.get('shared'),filed=a.get('filed'),reappeared=a.get('resurrected'),intercepted=b.get('attempts',0)>0,held=b.get('held'),retry=b.get('filed'),cleared=b.get('clear')))
  e=read(f.with_suffix('.edit'))['stale']
  assert e['confirmed'] and not e['errors'] and not e.get('review')
  extras[-1].update(archiveAfterEdit=e['filed'],newWords=e['changed'])
  for k,v in z.items():
   if v.get('review') or v.get('errors'):print(f.stem,k,v.get('review'),v['errors'])
 checked=f.with_suffix('.checked')
 if not checked.exists():continue
 for w,a in read(checked).items():
  for k,v in a.items():
   if v.get('review') or v.get('errors'):print(f.stem,k,v.get('review'),v['errors'])
  r=dict(**base,width=w,noOverflow=not a['initial']['overflow'],quiet=a['selection'].get('quiet'),text=a['selection'].get('saved'))
  for k in ['selection','caret','headline','abrupt']:
   x=a[k]
   r[k]=x.get('range') and x.get('replacement')
  r.update(pointer=a['pointer'].get('honored'),invalid=a['failed'].get('kept'),empty=a['filing'].get('empty'),once=a['filing'].get('once'))
  print(f.stem,w,[k for k,v in r.items() if not v])
  r.update(prompt=meta['prompt'],output=meta['output'])
  rows.append(r)
for name,data in [('checks.csv',rows),('followup.csv',extras)]:
 if data:
  with open(name,'w',newline='') as c:
   writer=csv.DictWriter(c,fieldnames=data[0])
   writer.writeheader();writer.writerows(data)
print(len(rows),'rows and',len(extras),'follow-ups')
