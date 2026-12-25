from pathlib import Path
import json,csv,sys
modes=['offline','online']
steps=['typed','peer','sent','next','before','reopen','final','other']
def read(f):return json.loads(f.read_text(encoding='utf8'))
def present(d):
 def line(k):
  row=d[k]
  state='Absent' if not row['count'] else 'Repeated' if row['count']>1 else 'Queued' if row['queued'] else 'In chat'
  if row['leak']:state+=' + leak'
  return [row['draft'] or 'Empty',state,('Saved' if d['notes'] else 'Lost edit') if k=='final' else 'Other' if k=='other' else 'Unchecked' if k=='reopen' else 'Original']
 return [line(k) for k in steps]
def trial(n,name,m):
 d=read(Path(str(n),name+'.'+m))
 ref=read(Path('../research-'+str(n),'outputs',name+'.json'))
 assert d['source']==ref['output'] and not d['errors'] and not d.get('issue'),(n,name,m,d.get('issue'),d['errors'])
 return d
if __name__=='__main__':
 rows=[]
 for n in [234,244]:
  for m in modes:
   for f in sorted(Path(str(n)).glob('*.'+m)):
    d=read(f)
    if d.get('issue') or d['errors'] or not d.get('setup'):
     print(n,f.name,d.get('issue'),d['errors'][:1],d.get('selected'))
     continue
    row=dict(study=n,name=f.stem,arm=f.stem.split('-')[-1],mode=m)
    for k in ['shared','sentOnce','nextReady','restored','revived','queueSafe','delivered','private','notes','pass']:row[k]=int(d[k])
    rows.append(row)
 print('observations',len(rows))
 for m in modes:
  for arm in ['control','nudge']:
   data=[r for r in rows if r['arm']==arm and r['mode']==m]
   if data:print(m,arm,len(data),{k:sum(x[k] for x in data) for k in list(rows[0])[4:]})
 if len(rows)==32:
  with open('results.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
