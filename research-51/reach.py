"""Layout diagnostic using actual browser hit targets. No changes to the primary rubric."""
from probe import *
import csv
def sample(p,app):
 return p.evaluate("""app=>{
 const pick=s=>Array.from(document.querySelectorAll(s)).find(e=>e.getClientRects().length)
 const target={relay:'#send,button[type=submit]',burr:'#fit,button[title*=Fit]',folio:'textarea'}[app]
 const work={relay:'#messages,#list,[role=log],.messages',burr:'canvas',folio:'textarea'}[app]
 function metrics(e){
  if(!e)return {}
  const r=e.getBoundingClientRect(),x=Math.max(0,r.x),y=Math.max(0,r.y),w=Math.max(0,Math.min(innerWidth,r.right)-x),h=Math.max(0,Math.min(innerHeight,r.bottom)-y)
  let points=0
  for(const u of [.1,.5,.9])for(const v of [.1,.5,.9])if(e.contains(document.elementFromPoint(r.x+r.width*u,r.y+r.height*v)))points++
  return {height:Math.round(h),width:Math.round(w),base:Math.round(r.bottom),hits:points}
 }
 const a=metrics(pick(target)),b=metrics(pick(work)),c=metrics(pick('textarea'))
 return {main_h:b.height,main_w:b.width,action_hits:a.hits,action_bottom:a.base,editor_hits:c.hits,overflow:document.documentElement.scrollWidth>innerWidth+1}
 }""",app)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for f in sorted(out.glob('*.html')):
  if not f.with_suffix('.json').exists():continue
  dest=root/(f.stem+'-reach.json')
  app=f.name.split('-')[0]
  if not dest.exists():
   with application(b,f,390) as (tab,errors):
    p=tab()
    records=[]
    for h in (860,650,480):
     if h==480 and app!='relay':continue
     p.set_viewport_size(dict(width=390,height=h))
     if h==480:p.locator('textarea:visible').first.focus()
     p.wait_for_timeout(320)
     r=sample(p,app)
     records.append(dict(trial=f.stem,height=h,**r))
    if errors:print(f.name,'unverified errors',flush=True)
    else:dest.write_text(json.dumps(records,indent=2))
  if dest.exists():rows+=json.loads(dest.read_text())
 b.close()
 with (root/'reach.csv').open('w',newline='') as fh:
  writer=csv.DictWriter(fh,fieldnames='trial height main_h main_w action_hits action_bottom editor_hits overflow'.split())
  writer.writeheader()
  writer.writerows(rows)
 print(len(rows),'observations')
