from ui import *
import csv
def one(a,b,j):return a[j]!=b[j] and a[1-j]==b[1-j]
rows=[]
for i,f in enumerate(files):
 def get(k):
  d=read(Path(f'{i}-{k}.json'))
  assert d.get('sha',d.get('source'))==sha(f.read_bytes()) and not d['errors'],(i,k)
  return d
 m=get('drag')
 t=get('independent')
 u=get('distinct-persist' if i==3 else 'unequal-persist')
 s=get('alternate' if i==6 else 'save')
 assert u['saved'][0]!=u['saved'][1]
 row=dict(app=f.stem)
 for j,side in enumerate(['left','right']):
  d=m[side];a,b,c=t[str(j)]
  row[side+'Drag']=one(a,b,j) and b==c
  row[side+'Cancel']=one(d['start'],d['cancel'][0],j) and d['start']==d['cancel'][1]
  row[side+'Click']=one(*u['track'][j],j)
 row['orbit']=m['changedPixels']>1000 and m['orbitStart']==m['orbit'][0]==m['orbit'][1]
 row['material']=min(s['pattern'],s['wood'])>1000
 row['savedAngles']=u.get('opened')==u['saved']
 row['alreadyRestored']=u.get('reloaded')==u['saved']
 rows.append(row)
with open('verified.csv','w',newline='') as stream:
 w=csv.DictWriter(stream,fieldnames=list(rows[0]))
 w.writeheader();w.writerows(rows)
for group in ['control','skill']:
 hits=[r for r in rows if r['app'].endswith(group)]
 print(group,{k:sum(r[k] for r in hits) for k in list(rows[0])[1:]})

