from pathlib import Path
import json,csv,sys
modes=['back','awake','back2','awake2']
steps=['queued','old','typed','ack','resumed','survivor','reopen','other']
def read(f):return json.loads(f.read_text(encoding='utf8'))
def present(r):
 def state(d):
  if d['count']==0:return 'Absent'
  if d['count']>1:return 'Repeated'
  return 'Queued' if d['queued'] else 'In chat'
 rows=[[r[k]['draft'] or 'Empty',state(r[k]),'Yes' if r[k]['leak'] else 'No'] for k in steps]
 if 'reasons' in r or r.get('events') or not r['verified']:
  if any(x[0]=='freeze' for x in r['events']) or not r['verified']:
   rows[4][1]+=' · '+('Resumed' if r['verified'] else ('Reloaded' if not r['events'] else 'Unverified'))
 return rows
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
    if d.get('issue') or d['errors']:
     print(n,f.name,d.get('issue'),d['errors'][:1])
     continue
    row=dict(study=n,name=f.stem,arm=f.stem.split('-')[-1],mode=m)
    for k in ['verified','initial','transition','private','draftBack','online','live','pass']:row[k]=int(d[k])
    row['recovered']=int(all(d[k] for k in ['initial','transition','private','draftBack','online']))
    rows.append(row)
    if not all(d[k] for k in ['verified','initial','transition']):
     print(n,f.name,row['verified'],row['initial'],row['transition'],d['events'],[d[k]['state'][-37:] for k in ['old','ack']])
 print('observations',len(rows))
 if len(rows)==64:
  with open('results.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
  for m in ['awake','back']:
   for arm in ['control','nudge']:
    data=[r for r in rows if r['arm']==arm and r['mode'].startswith(m)]
    print(m,arm,{k:sum(all(x[k] for x in data if x['study']==r['study'] and x['name']==r['name']) for r in data if r['mode']==m) for k in list(rows[0])[4:]})
