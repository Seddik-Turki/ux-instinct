from probe import *
old=root.parent/'research-408'
rows=[]
for run,model,_ in plan:
 for arm in ['control','previous','revised']:
  n=f"{run}-{model.split('-')[-1]}-"+('control' if arm=='control' else 'nudge')
  base=old if arm=='previous' else root
  f=base/'outputs'/(n+'.html')
  x=base/'checks'/(n+'.undo.json')
  y=(root/'earlier' if arm=='previous' else dest)/(n+'.essay.json')
  if not x.exists() or not y.exists():continue
  meta=matches(f)
  assert meta['hint']==('' if arm=='control' else get(base/'revised.txt').strip())
  row=dict(app=n,condition=arm)
  for field,path in [('label',x),('essay',y)]:
   r=read(path)
   assert r['source']==meta['output'] and not r['errors']
   a,b,c,d=[r[k]['values'] for k in ('latest','restored','undo','redo')]
   assert all('71.' in i and '83.' in i and '71.' in j and '83.' not in j for i,j in zip(a[:2],b[:2])),(field,n)
   for k in ['latest','restored','undo','redo']:assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==r[k]['sha']
   row[field+'Undo']=c[:2]==a[:2]
   row[field+'Redo']=c[:2]==a[:2] and d[:2]==b[:2]
   row[field+'Chat']=all(r[k]['values'][2]==a[2] and r[k]['sent']==1 for k in ['latest','restored','undo','redo'])
   row[field+'Effect']='both' if c[:2]==a[:2] else 'label' if c[:2]==[a[0],b[1]] else 'essay' if c[:2]==[b[0],a[1]] else 'neither' if c[:2]==b[:2] else 'other'
  rows.append(row)
  print(n,arm,row['labelEffect'],row['essayEffect'],row['labelChat'],row['essayChat'])
if rows:
 with open('both_fields.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
