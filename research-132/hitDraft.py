from workflow import *
def check(p,name):
 p.wait_for_timeout(850)
 interact(p,'home',name)
 interact(p,'toggle',name)
 write(p,fields(p,name)[1],draft)
 btn=getloc(p,'send',name)
 btn.scroll_into_view_if_needed(timeout=3000)
 p.wait_for_timeout(450)
 return btn.evaluate("""e=>{
 let b=e.getBoundingClientRect(),inside=0,cover=[];
 for(let j=0;j<7;j++)for(let i=0;i<7;i++){
  let hit=document.elementFromPoint(b.left+b.width*(i+.5)/7,b.top+b.height*(j+.5)/7)
  if(e.contains(hit))inside++;else cover.push(hit?.tagName+' '+hit?.className)
 }
 let center=document.elementFromPoint(b.left+b.width/2,b.top+b.height/2)
 return {rect:b.toJSON(),inside,center:e.contains(center),cover:[...new Set(cover)]}
 }""")
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError') or len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  dst=f.with_suffix('.hitDraft')
  if dst.exists():continue
  matches(f)
  rows={}
  for w in [1280,600,390,900]:
   with application(b,f,w) as (tab,errors):
    p=tab()
    try:
     rows[w]=check(p,name)
     if not rows[w]['center']:p.screenshot(path=f.with_suffix('.hitDraft'+str(w)+'.png'))
    except Exception as e:rows[w]=dict(issue=repr(e)[:135])
  dst.write_text(json.dumps(rows))
  print(name,[r.get('inside') for r in rows.values()],flush=True)
 b.close()

