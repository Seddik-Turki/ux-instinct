from workflow import *
from pathlib import Path
mixed='42 — نراجع المسودة (Mix B)؟\nRoom 47, take two.'
measure="""(e,[arabic,english])=>{
 const walk=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);
 let full='',nodes=[],n;
 while(n=walk.nextNode()){
  if(!n.parentElement.checkVisibility({visibilityProperty:true,opacityProperty:true}))continue;
  nodes.push([full.length,n]);full+=n.textContent;
 }
 function rect(index){
  const [start,t]=nodes.filter(([k])=>k<=index).at(-1);
  const range=document.createRange();
  range.setStart(t,index-start);range.setEnd(t,index-start+1);
  const b=range.getBoundingClientRect();
  return [b.left+b.width/2,b.top+b.height/2];
 }
 const a=full.indexOf(arabic),b=full.indexOf(english);
 if(a<0||b<0)return {found:false}
 const Q=rect(a+arabic.length-1),A=rect(a+arabic.indexOf('ن')),P=rect(b+english.length-1),E=rect(b+english.length-2);
 return {found:true,Q,A,P,E,sameRows:Math.abs(Q[1]-A[1])<3&&Math.abs(P[1]-E[1])<3,question:Q[0]<A[0],period:P[0]>E[0],separate:P[1]>Q[1]+5}
}"""
def run(tab,name,r):
 p=tab()
 p.set_default_timeout(6600)
 p.wait_for_timeout(830)
 interact(p,'home',name)
 t=fields(p,name)[1]
 t.click()
 p.keyboard.insert_text(mixed)
 p.wait_for_timeout(420)
 if t.input_value()!=mixed:
  r['available']=False
  return
 r['available']=True
 getloc(p,'send',name).click()
 p.wait_for_timeout(760)
 log=getloc(p,'log',name)
 r['positions']=m=log.evaluate(measure,mixed.splitlines())
 r['pass']=all(m.get(k) for k in ('found','sameRows','question','period','separate'))
 log.screenshot(path=out/(name+'.marks.png'))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  f=out/(name+'.html')
  dest=f.with_suffix('.marks')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors,source=matches(f)['output'])
   try:run(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:190]
   dest.write_text(json.dumps(r))
   print(name,r.get('available'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
