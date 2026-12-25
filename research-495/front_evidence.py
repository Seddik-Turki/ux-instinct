from foreground import *
def options():
 return ''.join('<optgroup label="'+"Chat stays visible · "+title+'">'+''.join(f'<option value="front.{m}{i}.{k}">{desc}</option>' for k,desc in stages.items())+'</optgroup>' for m,title in modes.items() for i in [1])
def inspect_case(n,m,i):
 path=folder/f'{n}.{m}.{i}.json';r=read(path)
 meta=matches(source(n))
 assert (r['source'],r['mode'],r['run'],r['hidden'])==(meta['output'],m,i,False)
 assert r['draft']['text']==first and r['press']['text']==first
 assert not r['blur'] and not any(e[0]=='visibilitychange' for e in r['events']),path
 expectedInputs={'idle':[],'replace':[second],'change':[second,first]}
 assert r['inputs']==[[True,True,v] for v in expectedInputs[m]],path
 events=iter(r['events'])
 for event in [['pointerdown',True,False,True,1]]:
  assert any(ev==event for ev in events),(path,event)
 up=any(ev==['pointerup',True,False,True,0] for ev in events)
 click=any(ev==['click',True,False,True,0] for ev in events)
 pics={}
 for k in stages:
  p=path.with_suffix('.'+k+'.jpg');a=r[k]
  assert a['visible'] and a['hidden']==(k in ['pending','retype']) and sha(p.read_bytes())==a['image']
  v={first:'Cue 64',second:'Cue 27','':'Empty'}.get(a['text'],'Other')
  caption=f"Draft {v} · Cue 64 sent {a['sent']} · Cue 27 sent {a['other']}"
  if k=='fresh' and not r['freshClick']:caption+=' · No fresh click'
  pics[f'front.{m}{i}.{k}']=p,caption
 expected=second if m=='replace' else first
 if m!='idle':
  assert r['pending']['text']==second and r['retype']['text']==expected,path
 else:assert r['shared']['text']==r['pending']['text']==r['retype']['text']
 early=any(r[k]['sent'] or r[k]['other'] for k in list(stages)[:6])
 def sent(k):return r[k]['sent']==int(expected==first) and r[k]['other']==int(expected==second) and not r[k]['text']
 def kept(k):return not r[k]['sent'] and not r[k]['other'] and r[k]['text']==expected
 shared=r['shared']['text']==first
 returned=r['resume']['text']==expected
 blocked=kept('release') and kept('reopen')
 fresh=r['freshClick'] and sent('fresh') and sent('final')
 stable=all(sent(k) for k in ['release','reopen','fresh','final'])
 seen=r['seen']==second
 remote=any(trust and not hidden and b for trust,hidden,b,a in r['writes'])
 ok=shared and returned and not early and up and click and not r['errors'] and (stable if m=='idle' else blocked and fresh)
 row=dict(app=n,arm=meta['arm'],mode=m,run=i,shared=shared,returned=returned,remote=remote,seen=seen,up=up,click=click,early=early,errors=len(r['errors']),released=r['release']['sent'],replacement=r['release']['other'],stored=r['reopen']['sent'],storedReplacement=r['reopen']['other'],blocked=blocked,fresh=fresh,stable=stable,complete=ok)
 return pics,row
def pair(n):return {k:v for m in modes for i in [1] for k,v in inspect_case(n,m,i)[0].items()}
if __name__=='__main__':
 rows=[inspect_case(n,m,i)[1] for n in cfg for m in modes for i in [1] if (folder/f'{n}.{m}.{i}.json').exists()]
 print(len(rows))
 for arm in ['control','prior','nudge']:
  for m in modes:
   group=[r for r in rows if r['arm']==arm and r['mode']==m]
   if group:print(arm,m,len(group),{k:sum(r[k] for r in group) for k in list(group[0])[4:]})
  print(arm,'all once',sum(sum(r['complete'] for r in rows if r['app']==n)==3 for n in cfg if n.endswith(arm)))
 if len(rows)==36:
  with open('foreground.csv','w',newline='') as g:
   w=csv.DictWriter(g,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

