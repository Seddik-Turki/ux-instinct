from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-347').resolve()))
from rotate import *
from check import equal,delta
n='show1-astra-nudge'
f=out/(n+'.html')
md=matches(f)
def run(p,tag,r):
 p.wait_for_timeout(790);top(p,n)
 def snap(k):
  v=view(p,n,k,Path(tag+'-'+k+'.jpg'))
  r[k]=[int(d.replace('°','')) for d in v['degrees'][-3:]]
  return r[k]
 a=snap('start')
 grip=read(f.with_suffix('.turn'))['grip']
 p.mouse.move(*grip);p.mouse.down()
 for j in range(1,17):p.mouse.move(*stroke(cfg[n]['pivot'],grip,j*2))
 p.mouse.up()
 d=snap('drag')
 assert delta(a[0],d[0])>20 and equal(a[1:],d[1:])
 for k in ['undo','redo','reset']:
  b=p.locator('button#'+k)
  r[k+'Enabled']=b.is_enabled()
  if r[k+'Enabled']:b.click()
  snap(k)
 r['undoOK']=equal(r['undo'],a)
 r['redoOK']=r['undoOK'] and equal(r['redo'],d)
 r['resetOK']=p.locator('#topView').get_attribute('aria-pressed')=='false'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for tag,keys in [('raw',[]),('two',['brief','send']),('five',['brief','send','undo','redo','reset'])]:
  s=get(f)
  for key in keys:
   for pre in ['<symbol id="','href="#']:
    assert s.count(pre+key+'"')==1
    s=s.replace(pre+key+'"',pre+'icon-'+key+'"')
  if tag=='two':assert s==get(Path('../research-348/variant-brief-send.html'))
  target=Path(tag+'.html').resolve()
  target.write_bytes(s.encode())
  r=dict(source=md['output'],output=sha(target.read_bytes()),diagnostic=True,keys=keys)
  trace=target.with_suffix('.json')
  trace.write_text(json.dumps(r))
  with application(b,target,1280) as (tab,errors):
   run(tab(),tag,r)
   assert not errors
   trace.write_text(json.dumps(r,indent=2))
   print(tag,r['undoOK'],r['redoOK'],r['resetOK'],flush=True)
 b.close()
