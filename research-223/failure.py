from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-219'))
from transfer import *
exec(get(root/'handoff.py').split('with sync_playwright()')[0])
exec(get(root/'sent.py').split('with sync_playwright()')[0])
name='show2-sol-nudge'
src=out/(name+'.html')
raw=get(src)
a='leaves.filter(revision => !acknowledged(project, revision.id))'
assert raw.count(a)==1
fixed=lab/'accepted.html'
fixed.write_bytes(raw.replace(a,'leaves.filter(revision => !read(storageKey("outbox", project, revision.id)))').encode())
fixed.with_suffix('.json').write_text(json.dumps(dict(source=matches(src)['output'],output=sha(fixed.read_bytes()))))
def failure(tab,r):
 p=tab()
 p.wait_for_timeout(850)
 interact(p,'home',name)
 interact(p,'toggle',name)
 def chat():return fields(p,name)[1]
 def send():getloc(p,'send',name).click();p.wait_for_timeout(420)
 def snap(key):
  r[key]=[chat().input_value(),getloc(p,'log',name).inner_text().count(draft)]
 write(p,chat(),draft)
 chat().evaluate("""el=>{
  const w=el.ownerDocument.defaultView.parent;
  const proto=w.Storage.prototype,set=proto.setItem;
  w.rollback=()=>{proto.setItem=set};
  proto.setItem=function(k,v){
   if(k.includes('outbox'))throw new DOMException('test','QuotaExceededError');
   return set.call(this,k,v)
  }
 }""")
 send()
 snap('failed')
 assert r['failed']==[draft,0],r['failed']
 chat().evaluate('e=>e.ownerDocument.defaultView.parent.rollback()')
 send()
 snap('retried')
 write(p,chat(),draft)
 send()
 snap('intentional')
 interact(p,'toggle',name)
 p.wait_for_timeout(900)
 snap('delivered')
 r['pass']=r['failed']==[draft,0] and r['retried']==['',1] and r['intentional']==r['delivered']==['',2]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in ['failure']:
  for rep in range(2):
   for f in ([src,fixed] if not rep else [fixed,src]):
    dst=lab/f'parent-{rep}-{f.stem}-{mode}.json'
    if dst.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=sha(f.read_bytes()),errors=errors,trial=mode,fixed=f==fixed)
     try:
      if mode=='failure':failure(tab,r)
      elif isinstance(mode,int):run_trial(tab,name,r,mode)
      else:check(tab,name,r,mode)
     except Exception as err:r['issue']=repr(err)[:170]
     dst.write_text(json.dumps(r))
     print(dst.name,r.get('pass'),r.get('issue'),flush=True)
 b.close()
