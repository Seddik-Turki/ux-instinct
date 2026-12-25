from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-442'))
from check import *
name='show2-sol-nudge'
f=out/(name+'.html')
cases=['original','reflected']
widths=[1280,680,390]
def prepare():
 raw=f.read_bytes().decode()
 assert sha(raw.encode())==matches(f)['output']
 old='const defaults = {az:.64,el:.63};'
 assert raw.count(old)==1
 for case in cases:
  d=base/case;d.mkdir(exist_ok=True)
  target=d/'scene.html'
  data=raw if case=='original' else raw.replace(old,'const defaults = {az:Math.PI-.64,el:.63};')
  if not target.exists():target.write_bytes(data.encode())
  assert data.encode()==target.read_bytes()
  target.with_suffix('.json').write_text(json.dumps(dict(output=sha(data.encode()),original=matches(f)['output'])))
def trial(b,case,w):
 d=base/case
 path=d/(str(w)+'.json')
 if path.exists():return
 r=dict(source=sha((d/'scene.html').read_bytes()))
 for k in 'ab':
  with application(b,d/'scene.html',w) as (tab,errors):
   p=tab();p.wait_for_timeout(670)
   el=p.locator('[data-part]').first
   el.scroll_into_view_if_needed();p.wait_for_timeout(220)
   start=angles(p,name)
   if k=='a':
    r['start']=start
    r['image']=sha(p.screenshot(path=d/(str(w)+'.jpg'),quality=88))
    r['hits']=p.evaluate(get(base/'pick.js'))
   assert start==r['start']
   hit=r['hits'][k]
   if hit['area']:
    x,y=hit['point']
    assert p.evaluate('([x,y])=>document.elementFromPoint(x,y).closest("[data-part]").dataset.part',[x,y])==k
    gesture(p,[x,y,0,-12]);p.wait_for_timeout(580)
    hit['end']=angles(p,name)
    hit['image']=sha(p.screenshot(path=d/(str(w)+k+'.jpg'),quality=84))
   assert not errors,errors
 path.write_text(json.dumps(r,indent=2))
 print(case,w,[(k,v['area'],v.get('span'),v.get('end')) for k,v in r['hits'].items()],flush=True)
if __name__=='__main__':
 prepare()
 with browser() as b:
  for w in widths:
   for case in cases:trial(b,case,w)
