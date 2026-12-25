from evidence import *
import evidence
evidence.folder=lab/'clicked'
rows=[]
cards=[]
for n in cfg:
 if not (evidence.folder/(n+'.center.json')).exists():continue
 r,path=load(out/(n+'.html'),'center')
 d=dict(app=n,focus=r['focus'],blocked=sum(e[5] for e in r['events']),still=r['start']['pct'],inward=r['in2']['pct'],after=r['after']['pct'],scroll=any(r[k]['scroll']!=r['still']['scroll'] for k in steps[:-1]),angles=all(r[k]['angle']==r['still']['angle'] for k in steps[:-1]))
 rows.append(d)
 if d['inward']>2:
  cards.append(''.join('<img width=320 src="'+str(path.with_suffix('.'+k+'.jpg').as_uri())+'">' for k in ('still','in2','after')))
print(len(rows),len(cards))
if len(rows)==12:
 with open('clicks.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 (lab/'inspect.html').write_text('<style>body{margin:0} img{vertical-align:top}</style>'+'<br>'.join(cards))
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  p=b.new_page(viewport=dict(width=960,height=215*len(cards)))
  p.goto((lab/'inspect.html').as_uri())
  assert p.evaluate('Array.from(document.images).every(x=>x.naturalWidth>0)')
  p.screenshot(path='confirm.jpg');b.close()
