from trial import *
import render449,base64,shutil
base=lab
names={'cancel':'Scroll and cancel','partial':'Short scroll and release','release':'Long scroll and release','steady':'No scroll and release'}
labels=titles
version=prepare
def steps(mode):return list(titles)
def results(case):
 for mode,(delta,cancel) in modes.items():
  for i in [1,2]:
   f=version(case);p=f.parent/f'{mode}{i}.json';r=read(p)
   assert r['source']==sha(f.read_bytes()) and r['spec']==grips[stem]['first']
   assert r['run']==i and r['mode']==mode
   events=r['events']
   assert [e[4] for e in events if e[0]=='wheel' and e[1]]==([delta] if delta else [])
   assert any(e[0]=='keydown' and e[6]=='Escape' for e in events)==cancel
   x,y,dx,dy=r['spec']
   moves=[e[2:4] for e in events if e[0]=='pointermove' and e[1] and e[5]==1]
   assert moves[moves.index([x+dx,y+dy])+1]==[x+dx+1,y+dy]
   for k in titles:assert r[k]['image']==sha(p.with_suffix('.'+k+'.jpg').read_bytes())
   yield p,r
def pair(case):
 res={}
 for p,r in results(case):
  for k in titles:
   a,b=r[k]['angles']
   res[p.stem+'.'+k]=p.with_suffix('.'+k+'.jpg'),f'Left · {a:g}° | Right · {b:g}° | Scroll · {r[k]["scroll"]} px'
 return res
def audit():
 d={c:{p.stem:r for p,r in results(c)} for c in cases};rows=[]
 for name,a in d['original'].items():
  b=d['adjusted'][name];steady=d['original']['steady'+str(a['run'])]
  assert all(a[k]['scroll']==b[k]['scroll'] for k in titles)
  assert a['drag']['angles']==b['drag']['angles']==steady['drag']['angles']
  for r in [a,b]:
   assert r['finish']['angles']==r['reopen']['angles']==r['start' if r['mode']=='cancel' else 'reverse']['angles']
   assert all(r[k]['angles'][1]==r['start']['angles'][1] for k in titles)
  rows.append([name,a['hold']['scroll'],*[round(abs(r['pixel']['angles'][0]-r['drag']['angles'][0]),2) for r in (a,b)],b['reverse']['angles']==steady['reverse']['angles']])
 print(rows);(lab/'metrics.json').write_text(json.dumps(rows,indent=2))
