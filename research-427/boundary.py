from audit import *
rows=[]
for n in cfg:
 path=dest/(n+'.boundary.json')
 if not path.exists():continue
 r=read(path); assert r['source']==matches(out/(n+'.html'))['output'] and not r['errors']
 a=r['latest']
 b=r['edition']
 seq=allm['boundary']
 assert 'Glass 37.' in r['typed']['values'][0]
 for k in seq:assert sha(path.with_suffix('.'+k+'.jpg').read_bytes())==r[k]['sha']
 row=dict(app=n,chat='unavailable' if cfg[n].get('noChat') else all(r[k]['sent']==1 and r[k]['values'][2]=='Review 94.' for k in seq),pose=all(same(a['angles'],r[k]['angles']) for k in seq))
 for k,expected in zip(seq,[b,None,b,a,b,r['typed']]):
  if expected:row[k]=r[k]['values'][:2]==expected['values'][:2]
 row['undoLocal']=zseq=r['undoTyping']['values'][:2]==r['restored']['values'][:2]
 row['bothUndo']=row['restored'] and zseq and row['undoEdition']
 row['fullRedo']=row['bothUndo'] and row['redoEdition'] and row['redoTyping']
 rows.append(row)
if rows:
 with open('boundary.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 for r in rows:print(r)

