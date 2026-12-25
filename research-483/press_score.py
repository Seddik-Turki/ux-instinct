from press import *
def options():
 return ''.join('<optgroup label="'+title+f" · Run {i}"+'">'+''.join(f'<option value="{m}{i}.{k}">{desc}</option>' for k,desc in stages.items())+'</optgroup>' for m,title in modes.items() for i in [1,2])
def inspect_case(n,m,i=1):
 path=folder/f'{n}.{m}.{i}.json';r=read(path)
 assert (r['source'],r['mode'],r['run'],r['hidden'])==(matches(source(n))['output'],m,i,True)
 assert r['draft']['text']==first and r['draft']['sent']==0 and r['press']['text']==first,path
 events=iter(r['events'])
 for event in [['pointerdown',True,False,True,1],['visibilitychange',True,True,False,None],['visibilitychange',True,False,False,None]]:
  assert any(ev==event for ev in events),(path,event)
 up=any(ev==['pointerup',True,False,True,0] for ev in r['events'])
 click=any(ev==['click',True,False,True,0] for ev in r['events'])
 pics={}
 for k in stages:
  p=path.with_suffix('.'+k+'.jpg');a=r[k]
  assert a['visible'] and not a['hidden'] and sha(p.read_bytes())==a['image']
  value={first:'original',second:'replacement','':'empty'}.get(a['text'],'other')
  cap=f"Composer {value} · Original sent {a['sent']} · Replacement sent {a['other']}"
  if k=='fresh' and not r['freshClick']:cap+=' · No fresh click'
  pics[m+str(i)+'.'+k]=p,cap
 if m=='change':assert r['pending']['text']==second,path
 else:assert r['shared']['text']==r['pending']['text'],path
 result=dict(app=n,arm=matches(source(n))['arm'],mode=m,run=i,shared=r['shared']['text']==first,up=up,click=click,press_sent=r['press']['sent'],before_new=r['resume']['text']==second,early_new=r['resume']['other'],sent=r['release']['sent'],unintended=r['release']['other'],stored_sent=r['reopen']['sent'],stored_new=r['reopen']['other'],draft=r['reopen']['text']==second,errors=len(r['errors']))
 assert r['pending']['other']==r['press']['other']==0
 trial=['draft','shared','press','pending','resume']
 result['early']=any(r[k]['sent'] or r[k]['other'] for k in trial)
 result['stable']=all(r[k]['sent']==1 and r[k]['other']==0 and not r[k]['text'] for k in ['release','reopen','fresh','final'])
 result['blocked']=all(r[k]['sent']==r[k]['other']==0 and r[k]['text']==second for k in ['release','reopen'])
 result['fresh']=r['freshClick'] and all(r[k]['sent']==0 and r[k]['other']==1 and not r[k]['text'] for k in ['fresh','final'])
 result['pass']=up and result['shared'] and not result['early'] and (result['stable'] and click if m=='idle' else result['blocked'] and result['fresh'])
 return pics,result
def pair(n):return {k:v for m in modes for i in [1,2] for k,v in inspect_case(n,m,i)[0].items()}
def needs(n):
 r=inspect_case(n,'change')[1]
 return r['unintended'] or r['stored_new']
if __name__=='__main__':
 rows=[]
 for p in sorted(folder.glob('*.json')):
  n,m,i,_=p.name.split('.')
  row=inspect_case(n,m,int(i))[1];rows.append(row)
  print(n,m,i,*[int(v) for v in list(row.values())[4:]])
 with open('metrics.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
