from gallery_build import *
rows=[]
for n in sorted(cfg):
 f=out/(n+'.html')
 row=dict(app=n,arm=matches(f)['arm'])
 for m in modes:
  path=data/(n+'.'+m+'.json')
  if not path.exists():continue
  d=read(path)
  if m=='sync':
   row.update({k:d[k] for k in ['shared','local','hidden','retired','notes','edited']})
   row['reopenedCopies']=d['reopen']['sent']
   row['revived']=d['reopen']['values'][2]==msg
  else:
   for k in ['observed','moved','pose','prose','draft']:row[m+'_'+k]=d[k]
   row[m+'_whileHidden']=same(d['start']['angles'],d['hiddenAngles'])
   row[m+'_active']=d['drag']['angles'][1];row[m+'_hiddenAngle']=d['hiddenAngles'][1]
   row[m+'_final']=d[stages[m][-1]]['angles'][1]
 if len(row)==28:assert len(pair(f))==13
 rows.append(row)
with open('results.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
for r in rows:print(r['app'],len(r),[k for k,v in r.items() if v is False and k!='revived'])
if all(len(r)==28 for r in rows):
 assert len(rows)==8
 print('All verified')
