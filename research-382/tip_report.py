from workflow import *
folder=root/'tips'
parts=['Cobalt','Coral','Mint']
def items(f):
 for i,name in enumerate(parts):
  for target in [0,120]:
   prefix=f'{f.stem}.{i}.{target}'
   path=folder/(prefix+'.json')
   if cfg[f.stem].get('broken') or cfg[f.stem].get('noPlan'):
    yield dict(name=f.stem,i=i,arm=name,target=target,available=False)
    continue
   v=read(path)
   assert v['source']==matches(f)['output'] and not v.get('issue') and not v['errors'],(prefix,v.get('issue'))
   assert v['events']==[[k,True,*v['tip']] for k in ['pointerdown','pointerup']]
   assert [v['pivot'],v['tip']]==cfg[f.stem]['weights'][i]
   a,b,c=[v[k][i] for k in ['start','stop','drop']]
   quiet=all(abs(v[k][j]-v['start'][j])<=1 for j in range(3) if i!=j for k in ['grab','stop','drop'])
   assert v['passed']==(abs(b-target)<=1 and abs(a-target)>=5 and quiet and abs(c-a)<=1 and abs(v['grab'][i]-a)<=1)
   yield dict(name=f.stem,i=i,arm=name,target=target,available=True,start=a,stop=b,drop=c,miss=round(abs(c-a),2),orientation=v['orientation'],surface=v['surface'],quiet=quiet,reached=v['reached'],passed=v['passed'])
def summaries(f):
 for r in items(f):
  i=r['i'];t=r['target'];name=r['arm']
  key=f'tip.{i}.{t}'
  if not r['available']:
   yield key,f.with_suffix('.1280.jpg'),'Front view unavailable.'
   continue
  caption=f"{name} · Start {r['start']:g}° · At stop {r['stop']:g}° · Back at start {r['drop']:g}°"
  if not r['quiet']:caption+=' · Another arm moved'
  yield key,folder/(f'{f.stem}.{i}.{t}.drop.jpg'),caption
if __name__=='__main__':
 rows=[]
 for n in cfg:
  f=out/(n+'.html')
  if '--partial' in sys.argv and not (folder/(n+'.2.120.json')).exists():continue
  group=list(items(f));rows+=group
  print(n,sum(x.get('passed',False) for x in group),[x.get('miss') for x in group],max(abs(x.get('orientation',0)) for x in group))
 if '--partial' not in sys.argv:
  assert len(rows)==48
  with open(folder/'scores.csv','w',newline='') as stream:
   w=csv.DictWriter(stream,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
   w.writeheader();w.writerows(rows)
