from compose import *
def checkchat(n,m):
 f=out/(n+'.html');path=dest/(n+'.'+m+'.json')
 r=read(path)
 assert r['source']==matches(f)['output'] and not r['errors']
 assert r['first']['draft']=='Brick 42' and 'Slate 77' in r['second']['draft']
 assert [r[k]['online'] for k in seq]==[m=='connected']*3+[True]*3
 for k in seq:assert r[k]['sha']==sha(path.with_suffix('.'+k+'.jpg').read_bytes())
 return dict(app=n,mode=m,clear=not r['press']['draft'],newer=r['second']['draft']==r['online']['draft']=='Slate 77',first=r['reload']['first'],second=r['reload']['second'],empty=not r['reload']['draft'])
if __name__=='__main__':
 rows=[checkchat(n,m) for n in cfg for m in ['queued','connected'] if (dest/(n+'.'+m+'.json')).exists()]
 with open('delivery.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 print(len(rows),[r for r in rows if not(r['clear'] and r['newer'] and r['first']==r['second']==1 and r['empty'])])
