from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-212'))
from transfer import *
name='show2-sol-nudge'
src=out/(name+'.html')
fixed=lab/'early.html'
matches(src)
assert sha(fixed.read_bytes())==read(fixed.with_suffix('.json'))['output']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for rep in range(2):
  for file in ([src,fixed] if not rep else [fixed,src]):
   dst=lab/f'gate-{rep}-{file.stem}.json'
   if dst.exists():continue
   with application(b,file,1280) as (tab,errors):
    p=tab()
    p.set_default_timeout(9000)
    p.wait_for_timeout(850)
    interact(p,'home',name)
    interact(p,'toggle',name)
    area=lambda:fields(p,name)[1]
    write(p,area(),draft)
    area().evaluate("""el=>{
      const w=el.ownerDocument.defaultView;
      const original=w.setTimeout.bind(w);
      w.testWait=[];
      w.setTimeout=(fn,ms,...args)=>{
       if(ms!==80)return original(fn,ms,...args);
       w.testWait.push(()=>fn(...args));return -1
      }
    }""")
    getloc(p,'send',name).click()
    assert area().evaluate('e=>e.ownerDocument.defaultView.testWait.length')==1
    r=dict(source=sha(file.read_bytes()),errors=errors,afterClick=area().input_value())
    p.keyboard.type('Next paragraph',delay=35)
    r['whileWaiting']=area().input_value()
    area().evaluate('e=>e.ownerDocument.defaultView.testWait.shift()()')
    p.wait_for_timeout(800)
    r['after']=area().input_value()
    r['copies']=getloc(p,'log',name).inner_text().count(draft)
    r['pass']=r['afterClick']=='' and r['whileWaiting']==r['after']=='Next paragraph' and r['copies']==1 and not errors
    dst.write_text(json.dumps(r))
    print(dst.name,r['pass'],flush=True)
 b.close()
