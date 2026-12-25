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
 assert len(r['targets'])==2
 for t in r['targets']:
  assert t[:4]==known['item'][:4] and (t[1] or t[4].startswith('Left'))
 def tabs(key):
  count=sum(t[0]=='Tab' for t in r[key])
  assert 1<=count<=26
  return [['Tab',True,False]]*count
 right=['ArrowRight',True,False]
 assert r['keys']==tabs('keys')+([right,['ArrowLeft',True,False]] if m=='round' else []),path
 assert r['events']==tabs('events')+[right,['visibilitychange',True,True],['visibilitychange',True,False],['Control',True,False],['z',True,False]],path
 pics={}
 for k in stages:
  a=r[k];p=path.with_suffix('.'+k+'.jpg')
  assert not a['hidden'] and sha(p.read_bytes())==a['image']
  x,y=a['angles'];cap=f'Left {x:g}° · Right {y:g}°'
  pics[m+'.'+k]=p,cap
 start=r['start']['angles']
 assert start==known['start']
 next_pose=known['next']
 other=[next_pose[0]+1,next_pose[1]] if m=='round' else next_pose
 stable=all(r[k]['angles'][1]==start[1] for k in stages)
 result=dict(app=n,arm=matches(f)['arm'],mode=m,run=i,render=not cfg[n].get('renderFailed'),stable=stable,edit=r['edit']['angles']==next_pose,shared=r['before']['angles']==next_pose,moved=r['out']['angles']==other,back=r['back']['angles']==next_pose,resume=r['resume']['angles']==next_pose)
 for k in ['undo','alone','reopen']:result[k]=r[k]['angles'][0]-next_pose[0]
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
