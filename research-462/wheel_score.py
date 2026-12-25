from wheels import *
import csv
from PIL import Image,ImageChops
titles=['Hover','Hold still','Wheel inward','Inward again','Wheel outward','Outward again','Hold still','Reopen']
def options():
 return ''.join('<optgroup label="'+title+'">'+''.join(f'<option value="{key}.{k}">{desc}</option>' for k,desc in zip(steps,titles,strict=True))+'</optgroup>' for key,title in [('hover','Hover over lens'),('focus','Click lens first')])
def load(f,key):
 path=folder/f'{f.stem}.{key}.json'
 r=read(path)
 assert r['app']==f.stem and r['field']==key and r['source']==matches(f)['output'] and not r['errors']
 x,y=r['point']
 assert [a[:4] for a in r['events']]==[[True,d,x,y] for d in (-120,-120,120,120)],(f.stem,r['events'])
 a,b=grips[f.stem]['first'],grips[f.stem]['first']
 box=(max(0,x-230),max(0,y-170),min(1280,x+230),min(860,y+170))
 def crop(k):
  img=path.with_suffix('.'+k+'.jpg')
  assert r[k]['image']==sha(img.read_bytes())
  with Image.open(img) as im:return im.convert('L').crop(box)
 baseline=crop('still')
 for k in steps:
  h=ImageChops.difference(crop(k),baseline).histogram()
  r[k]['pct']=round(100*sum(h[17:])/sum(h),3)
 return r,path
def pair(f,broken):
 assert not broken
 pics={}
 for key in ['hover','focus']:
  r,path=load(f,key)
  for k in steps:
   v=r[k]
   pics[key+'.'+k]=path.with_suffix('.'+k+'.jpg'),f'Doors · {v["angle"][0]:g}° / {v["angle"][1]:g}° | Viewer pixels changed · {v["pct"]:.1f}% | Page scroll · {v["scroll"][1]} px'
 return pics
def audit():
 rows=[]
 for n in cfg:
  for key in ['hover','focus']:
   if not (folder/f'{n}.{key}.json').exists():continue
   r,path=load(out/(n+'.html'),key)
   row=dict(app=n,arm=n.split('-')[-1],field=key,target=r['events'][0][4],blocked=sum(int(e[5]) for e in r['events']),angles=all(r[k]['angle']==r['start']['angle'] for k in steps),scroll=any(r[k]['scroll']!=r['start']['scroll'] for k in steps))
   row.update({k:r[k]['pct'] for k in steps})
   row['response']=row['in2']>max(2,3*row['start'])
   print(n,key,row['target'],row['blocked'],row['angles'],row['scroll'],row['start'],row['in2'],row['after'])
   rows.append(row)
 if len(rows)==24:
  with open('wheel_metrics.csv','w',newline='') as h:
   w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=='__main__':audit()
