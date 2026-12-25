from trial import *
steps=['typed','before','after','one','two','final','reopen']
def samples(f):
 r={}
 for m in modes:
  d=read(lab/(f.stem+'.'+m))
  assert d['source']==matches(f)['output'] and not d.get('issue') and not d['errors'],(f,m,d.get('issue'))
  r[m]=[d[k] for k in steps]
 return r
if __name__=='__main__':
 rows=[]
 for f in sorted(out.glob('*.html')):
  samples(f)
  for m in modes:
   d=read(lab/(f.stem+'.'+m))
   rows.append(dict(app=f.stem,arm=f.stem.split('-')[-1],mode=m,**{k:int(d[k]) for k in ['kept','history','draft','private','saved','pass']}))
 with open('results.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 for m in modes:
  for a in ['control','nudge']:
   print(m,a,[sum(r[k] for r in rows if r['mode']==m and r['arm']==a) for k in list(rows[0])[3:]])
