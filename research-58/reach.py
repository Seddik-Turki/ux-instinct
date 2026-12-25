from extra import *
import sys
def probe(p,sel):
 loc=p.locator(sel).first
 if not loc.count() or not loc.is_visible():return {'visible':False}
 result=loc.evaluate("""e=>{let b=e.getBoundingClientRect(),d=e.ownerDocument,area=d.elementFromPoint(b.x+b.width/2,b.y+b.height/2);return {visible:true,onScreen:!!area&&e.contains(area),controllers:[...(function*(x){for(;x;x=x.parentElement)yield x})(e.parentElement)].filter(n=>n.scrollHeight>n.clientHeight+1&&['auto','scroll'].includes(getComputedStyle(n).overflowY)).map(n=>[n.tagName,n.className,n.scrollHeight-n.clientHeight])}}""")
 if result['onScreen']:result['reachable']=True
 else:
  result['reachable']=False
  for i in range(8):
   loc.evaluate("""e=>{for(let a=e.parentElement;a;a=a.parentElement){if(a.scrollHeight>a.clientHeight&&['scroll','auto'].includes(getComputedStyle(a).overflowY)){a.scrollTop+=a.clientHeight*.55;return}}
   if(!['hidden','clip'].includes(getComputedStyle(document.body).overflowY))window.scrollBy(0,innerHeight*.55)}""")
   p.wait_for_timeout(60)
   if loc.evaluate("e=>{let b=e.getBoundingClientRect();return e.contains(document.elementFromPoint(b.x+b.width/2,b.y+b.height/2))}"):
    result['reachable']=True
    break
  if result['reachable']:result['steps']=i+1
 return result
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage-*.html')):
  dest=root/(f.stem+'-reach.json')
  if dest.exists():continue
  r={}
  for w,h in [(390,860),(390,640),(820,390)]:
   row=r[str((w,h))]={}
   with application(b,f,w) as (tab,errors):
    for sel in ('#home','#turn','#x'):
     p=tab()
     p.set_viewport_size(dict(width=w,height=h))
     p.wait_for_timeout(210)
     row[sel]=probe(p,sel)
     p.close()
    row['errors']=errors
   print(f.stem,w,h,[row[s].get('reachable') for s in ('#home','#turn','#x')],flush=True)
  dest.write_text(json.dumps(r,indent=2))
 b.close()
