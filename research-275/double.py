from test import *
import math
def trial(p,name,r,m):
 p.wait_for_timeout(810)
 start=coords(p,name)
 x,y=read(out/(name+'.narrow'))['point'][:2]
 c=p.locator('canvas:visible').first
 r['start']=start
 r['rect']=[c.bounding_box()]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+45,y+21,steps=11)
 r['preview']=coords(p,name)
 for i,amount in enumerate([52,-26]):
  if m=='twice':p.add_style_tag(content=f'body{{translate:0 {amount}px!important;transition:none!important}}')
  p.wait_for_timeout(340)
  r['rect'].append(c.bounding_box())
  p.mouse.move(x+47+i*2,y+21)
  r['move'+str(i)]=coords(p,name)
 p.mouse.up()
 r['end']=coords(p,name)
 r['undo']=press(p,name,'Control+z')
 r['redo']=press(p,name,'Control+Shift+z')
 r['history']=change(start,r['end'],1) and r['undo']==start and r['redo']==r['end']
 r['cancel']=r['end']==start
 r['picked']=change(start,r['preview'],1)
 for i,amt in enumerate([0,52,-26]):
  expected=r['rect'][0].copy()
  if m=='twice':expected['y']+=amt
  assert r['rect'][i]==expected
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  if not f.with_suffix('.narrow').exists():continue
  for mode in ['unshifted','twice']:
   dest=f.with_suffix('.'+mode)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors,source=matches(f)['output'])
    trial(tab(),f.stem,r,mode)
    assert not errors
    dest.write_text(json.dumps(r))
  a,d=[read(f.with_suffix('.'+m)) for m in ['unshifted','twice']]
  assert a['preview']==d['preview']
  print(f.stem,[round(math.dist(a[k][1],d[k][1]),3) for k in ['move0','move1','end']],d['cancel'],d['history'],flush=True)
 b.close()
