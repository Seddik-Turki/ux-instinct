from pathlib import Path
import sys
lab=Path.cwd()
old='reference' in sys.argv
if old:sys.path.insert(0,str(lab.parent/'research-212'))
from exercise import *
dest=lab/('historical' if old else 'pending')
dest.mkdir(exist_ok=True)
def examine(tab,name,r,offline):
 p=tab()
 p.set_default_timeout(7400)
 p.wait_for_timeout(800)
 interact(p,'home',name)
 if offline:interact(p,'toggle',name)
 def current():return fields(p,name)[1]
 def snap(stage):
  text=getloc(p,'log',name).inner_text()
  r[stage]=dict(value=current().input_value(),focus=current().evaluate("e=>e.ownerDocument.hasFocus() && e.ownerDocument.activeElement===e"),copies=text.count(draft),leak='Next paragraph' in text)
 write(p,current(),draft)
 assert current().input_value()==draft
 btn=getloc(p,'send',name)
 btn.evaluate("""el=>{
  const w=el.ownerDocument.defaultView;
  let blocked=false,resume;
  const wait=new Promise(resolve=>resume=resolve);
  const delays=[],seen=[];
  const set=w.setTimeout.bind(w);
  w.setTimeout=(fn,ms,...args)=>{
   if(!blocked||typeof fn!=='function')return set(fn,ms,...args);
   delays.push(ms??0);
   return set(function(...a){seen.push(ms??0);wait.then(()=>fn.apply(this,a))},ms,...args)
  };
  w.addEventListener('click',e=>{
   if(!e.composedPath().includes(el))return;
   blocked=true;
   set(()=>blocked=false,0)
  },true);
  w.__testGate=()=>{blocked=false;resume();return {delays,seen}};
 }""")
 btn.click()
 snap('clicked')
 p.keyboard.type('Next paragraph',delay=32)
 snap('pending')
 r['timers']=btn.evaluate('e=>e.ownerDocument.defaultView.__testGate()')
 p.wait_for_timeout(1450)
 snap('settled')
 p.close()
 p=tab()
 p.set_default_timeout(7400)
 p.wait_for_timeout(920)
 interact(p,'home',name)
 snap('reopened')
 r['pass']=r['clicked']['value']=='' and r['clicked']['focus'] and all(r[k]['value']=='Next paragraph' and not r[k]['leak'] for k in ['pending','settled','reopened']) and r['settled']['copies']==r['reopened']['copies']==1
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  for offline in [True,False]:
   dst=dest/(name+('.offline' if offline else '.online'))
   if dst.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors,offline=offline)
    try:examine(tab,name,r,offline)
    except Exception as e:r['issue']=repr(e)[:220]
    dst.write_text(json.dumps(r))
    print(name,offline,r.get('pass'),r.get('timers'),r.get('issue'),flush=True)
 b.close()
