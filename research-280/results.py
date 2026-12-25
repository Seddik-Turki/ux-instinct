from common import *
scenes={'offline':['composed','sent','drafted','switched','back','reopen','final'],'peer':['composed','sent','drafted','switched','final']}
scenes['repeat']=['one','two','next','firstConnect','offline','again','opened']
scenes['focus']=['before','click','typed','selected','opened']
def trial(name,k):
 f=out/(name+'.html')
 if k in ['repeat','focus']:
  v='278' if name.endswith('control') else root.name[-3:]
  r=read(root.parent/'research-281'/(('focus-' if k=='focus' else '')+v)/(name+'.json'))
 else:r=read(f.with_suffix('.'+k))
 assert r['source']==matches(f)['output'] and not r['errors'] and not r.get('issue'),(name,k,r.get('issue'),r['errors'])
 return r
def present(name,k):
 d=trial(name,k)
 rows=[]
 for step in scenes[k]:
  x=d[step]
  note=('Focused' if x['focused'] else 'Away') if k=='focus' else '—' if k=='repeat' else 'Other walk' if step=='switched' and k=='offline' and not x['prefix'] else 'Edited' if x['note'] else 'Original' if x['raw'] else 'Changed'
  text=str(x['count'])+(' queued' if x['count'] and x.get('pending') else '')
  rows.append([note,text,x['chat'] if x['chat'] in ['Signal 419','Pine 826'] else 'Other' if x['chat'] else 'Empty'])
 return rows
def report():
 rows=[]
 for k in scenes:
  for f in sorted(out.glob('*.'+k)):
   name=f.stem
   d=trial(name,k)
   rows.append(dict(name=name,arm=name.split('-')[-1],mode=k,pending=int(d['sent']['pending']),undo=int(d.get('undo',False)),redo=int(d.get('redo',False)),**{j:int(d[j]) for j in ['setup','accepted','next','private','copy','retained','online','briefing','clean','ok']}))
 for k in scenes:
  for arm in ['control','nudge']:
   g=[d for d in rows if d['mode']==k and d['arm']==arm]
   if g:print(k,arm,len(g),{key:sum(r[key] for r in g) for key in list(rows[0])[3:]})
 if len(rows)==16:
  with open('results.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
if __name__=='__main__':report()
