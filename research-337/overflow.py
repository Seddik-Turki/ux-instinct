from workflow import *
diagnose="""()=>{
const w=innerWidth;
const elements=[];
for(const e of document.body.querySelectorAll('*')){
 const b=e.getBoundingClientRect();
 if(!e.checkVisibility({opacityProperty:true,visibilityProperty:true})||b.height<2||b.width<2||b.right<w+1)continue;
 let parent=e.parentElement,inside=false;
 while(parent&&parent!==document.body){
  if(getComputedStyle(parent).overflowX!=='visible'&&parent.getBoundingClientRect().right<=w+1){inside=true;break}
  parent=parent.parentElement;
 }
 if(!inside)elements.push([e.tagName,e.id||e.getAttribute('class'),Math.round(b.left),Math.round(b.right),e.matches("input,button,textarea,a,[role=button]")]);
}
return {w,scroll:document.documentElement.scrollWidth,elements}
}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sorted(cfg):
  f=out/(n+'.html')
  for w in [320,390,600,768,1280]:
   if not f.with_suffix('.'+str(w)).exists() or not read(f.with_suffix('.'+str(w)))['layout']['overflow']:continue
   path=f.with_suffix('.wide'+str(w))
   if path.exists():continue
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.wait_for_timeout(780)
    r=p.evaluate(diagnose)
    r['source']=matches(f)['output']
    r['errors']=errors
    r['controls']=[x for x in r['elements'] if x[-1]]
    path.write_text(json.dumps(r))
    print(n,w,r['scroll'],r['elements'][:3],r['controls'][:3],flush=True)
 b.close()
