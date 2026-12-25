from transfer import *
exec(get(root/'visual.py').split('with sync_playwright()')[0])
token='FLR2026'+('JX84QM9027'*7)
measure=r"""([e,token])=>{
 const rows=[e,...e.querySelectorAll('*')].filter(t=>t.textContent.includes(token)&&t.checkVisibility())
 const target=rows.at(-1)
 if(!target)return {present:false}
 const range=document.createRange()
 const walker=document.createTreeWalker(target,NodeFilter.SHOW_TEXT)
 let n;while(n=walker.nextNode())if(n.textContent.includes(token))break
 if(!n)return {present:true,unsplit:false}
 const start=n.textContent.indexOf(token)
 range.setStart(n,start);range.setEnd(n,start+token.length)
 const rects=[...range.getClientRects()]
 const b=e.getBoundingClientRect()
 return {present:true,lines:rects.length,outside:rects.some(z=>z.left<Math.max(b.left,0)-2||z.right>Math.min(innerWidth,b.right)+2),xscroll:e.scrollWidth-e.clientWidth,doc:document.documentElement.scrollWidth-innerWidth}
}"""
def longline(p,f,w,r):
 p.set_default_timeout(6000)
 p.wait_for_timeout(820)
 name=f.stem
 t=fields(p,name)[1]
 t.click()
 p.keyboard.insert_text('Please confirm this order reference '+token)
 getloc(p,'send',name).click()
 p.wait_for_timeout(820)
 log=getloc(p,'log',name)
 r['bounds']=log.evaluate('(e,token)=>('+measure+')([e,token])',token)
 r['check']=inspect(p)
 p.screenshot(path=f.with_suffix('.long'+str(w)+'.jpg'),type='jpeg',quality=85)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  for w in [320,390,820,1280]:
   dest=f.with_suffix('.long'+str(w))
   if dest.exists():continue
   with application(b,f,w) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:longline(tab(),f,w,r)
    except Exception as err:r['issue']=str(err)[:130]
    dest.write_text(json.dumps(r))
    print(name,w,r.get('bounds'),r.get('issue'),flush=True)
 b.close()
