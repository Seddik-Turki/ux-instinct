from trial import *
import csv
def options():
 return ''.join('<optgroup label="'+title+'">'+''.join(f'<option value="{m}.{k}">{desc}</option>' for k,desc in stages.items())+'</optgroup>' for m,title in scenarios.items())
def inspect_case(f,m,i=1):
 n=f.stem
 path=folder/f'{n}.{m}.{i}.json'
 r=read(path)
 assert (r['source'],r['mode'],r['run'],r['spec'])==(matches(f)['output'],m,i,grips[n]['first'])
 assert not r['errors']
 _,idx,known=tab_evidence.assess(f)
 assert r['keys']==[['Tab',True,False]]*(int(idx)+1)+[['ArrowRight',True,False]]
 events=iter(r['events'])
 held=m=='hold'
 seq=[('pointerdown',False,1)] if held else []
 seq+=[('pointermove',False,int(held)),('visibilitychange',True,None),('visibilitychange',False,None),('pointermove',False,int(held))]
 if held:seq.append(('pointerup',False,0))
 for kind,h,b in seq:
  assert any(ev[:4]==[kind,True,h,b] for ev in events),(path,kind)
 pics={}
 for k in stages:
  a=r[k];p=path.with_suffix('.'+k+'.jpg')
  assert not a['hidden'] and sha(p.read_bytes())==a['image']
  x,y=a['angles'];cap=f'Left {x:g}° · Right {y:g}°'
  pics[m+'.'+k]=p,cap
 start=r['start']['angles']
 assert start==known['start']
 match=(r['hold']['angles'][0]!=start[0] if held else r['hold']['angles']==start) and not cfg[n].get('renderFailed')
 stable=all(r[k]['angles'][1]==start[1] for k in stages)
 result=dict(app=n,arm=matches(f)['arm'],mode=m,run=i,matched=bool(match),stable=stable,clean=r['before']['angles']==start,step=r['remote']['angles'][0]-r['before']['angles'][0]==1)
 for k in ['remote','resume','late','release','alone','reopen']:result[k]=r[k]['angles']==known['next']
 return pics,result
def pair(f,broken):
 return {k:v for m in scenarios for k,v in inspect_case(f,m)[0].items()}
if __name__=='__main__':
 rows=[]
 for p in sorted(folder.glob('*.json')):
  n,m,i,_=p.name.split('.')
  row=inspect_case(out/(n+'.html'),m,int(i))[1]
  rows.append(row)
  print(n,m,i,*[int(v) if v!=None else '-' for v in list(row.values())[4:]])
 with open('metrics.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
