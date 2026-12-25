from jobs import *
import csv
d=here/'stage'
rows=[]
for n,run,m,arm,f,r in jobs():
 if n!=515:continue
 result=dict(run=run,model=m,arm=arm)
 for w in [1280,390,680]:
  p=d/f'{f.stem}-{w}.json'
  t=read(p)
  assert t['source']==r['output'] and not t['errors'] and not t.get('issue'),p
  results=[];holds=[]
  for c in t['controls']:
   i=c['i'];a=c['before'];z=c['plus']
   assert sha(p.with_suffix(f'.{i}.jpg').read_bytes())==c['view']
   results.append(c['hit'] and c['focus'] and z[i]>a[i] and z[1-i]==a[1-i] and c['minus']==a)
   if w==680:holds.append(c['hold'][i]>z[i] and c['hold'][1-i]==a[1-i] and c['undo']==a and c['redo']==c['hold'] and c['reset']==a)
  result[str(w)+'_steps']=len(results)==2 and all(results)
  if w==680:result.update(grouped=len(holds)==2 and all(holds),restored=t['return']==t['initial'])
  if w==1280:result.update(pointer=t['scrollAfter']==t['scrollBefore'] and t['drag'][1]!=t['dragBefore'],text=t.get('edited') and t.get('localUndo'))
 for op in ('drag','cancel'):
  checks=[]
  for i in [0,1]:
   p=d/(f.stem+f'-{i}-{op}.json')
   t=read(p);assert t['source']==r['output'] and sha(p.with_suffix('.jpg').read_bytes())==t['image'] and not t['errors']
   checks.append(t['ok'])
  result[op]=all(checks)
 e=read(d/(f.stem+'-editor.json'))
 assert e['source']==r['output'] and not e['errors'] and 'issue' not in e
 result['text']=e['edit'] and e['undo']
 rows.append(result)
assert len(rows)==12
with open('stage-results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for row in rows:print(row['run'],row['model'],row['arm'],{k:v for k,v in row.items() if not v})
