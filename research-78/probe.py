from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-66'))
import csv,hashlib,json,re
root=here.parent/'research-66'
out=root/'outputs'
sys.path.insert(0,str(here.parent/'research-63'))
from buildreview import render,read,get
from extra import application,sync_playwright
def matches(f):
 meta=read(f.with_suffix('.json'))
 assert meta['output']==hashlib.sha256(f.read_bytes()).hexdigest()
 assert meta['prompt']==read(root/'freeze.json')['prompts']['relay']
 return meta
import time
one='Cedar 418'
two='Willow 792'
def field(p):return p.locator('textarea:visible').first
def act(p,label):return p.get_by_role('button',name=re.compile('^'+label+r'\b',re.I)).first
def room(p,label):
 act(p,label).click()
 p.wait_for_timeout(170)
def send(p):
 x=p.locator('form button:visible').last
 if x.count() and x.is_enabled():x.click();p.wait_for_timeout(360);return True
 return False
def draft(p,value):
 field(p).fill(value)
 p.wait_for_timeout(470)
def snap(p):
 s=p.locator('body').inner_text()
 return dict(draft=field(p).input_value(),one=s.count(one),two=s.count(two),summary=s[:500])
def switch(p):
 a=p.locator('#link')
 if not a.count():a=p.get_by_role('button',name=re.compile('online|offline|connect',re.I)).first
 return a
files={m+'-'+k:(root/'revision' if k=='revised' else out)/('relay-'+m+'-'+('guided' if k=='revised' else k)+'.html') for k in ['control','revised','guided','prior'] for m in ['sol','astra']}
one='みなと'
two='港'
def measure(tab,r):
 a=tab()
 room(a,'Props')
 draft(a,'')
 b=tab()
 room(b,'Props')
 assert field(b).input_value()==''
 x=field(a)
 a.bring_to_front()
 x.focus()
 x.evaluate("""e=>{window.trace=[];e.setSelectionRange(0,0);for(let n of ['compositionstart','input','compositionend'])e.addEventListener(n,v=>trace.push([n,v.isTrusted,v.isComposing,e.value]))}""")
 cdp=a.context.new_cdp_session(a)
 cdp.send('Input.imeSetComposition',dict(text=one,selectionStart=3,selectionEnd=3))
 a.wait_for_timeout(600)
 r['events']=a.evaluate('trace')
 assert any(v[:3]==['input',True,True] for v in r['events'])
 r['visible']=field(b).input_value()
 r['stored']=a.evaluate("t=>Object.values(localStorage).some(s=>s.includes(t))",one)
 r['stillComposing']=not any(v[0]=='compositionend' for v in a.evaluate('trace'))
 assert r['stillComposing']
 button=b.locator('form button:visible').last
 r['sent']=bool(r['visible'].strip() and button.count() and button.is_enabled())
 if r['sent']:button.evaluate('e=>e.click()')
 b.wait_for_timeout(360)
 r['exposed']=one in r['visible'] and r['sent']
 r['live']=snap(b)
 a.wait_for_timeout(300)
 r['beforeCommit']=x.input_value()
 r['earlyEnd']=a.evaluate("trace.some(e=>e[0]=='compositionend')")
 cdp.send('Input.insertText',dict(text=two))
 a.wait_for_timeout(600)
 r['afterCommit']=x.input_value()
 r['events']=a.evaluate('trace')
 b.close()
 a.close()
 c=tab()
 c.wait_for_timeout(300)
 r['pairs']=c.evaluate('Object.entries(localStorage)')
 for name in ['Props','Sound']:
  room(c,name)
  r[name]=snap(c)
 v=r['Props']
 r.update(leaked=v['one']>0,final=two==v['draft'],clean=one not in v['draft'],isolated=not r['Sound']['draft'] and not r['Sound']['one'] and not r['Sound']['two'])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for k,f in files.items():
   meta=matches(f)
   dest=here/(k+'.json')
   if dest.exists() and 'earlyEnd' in read(dest):continue
   with application(b,f,1280) as (tab,errors):
    r=dict(sha=meta['output'],model=meta['model'],errors=errors)
    measure(tab,r)
    assert not errors
   dest.write_text(json.dumps(r,indent=1))
   print(k,r['exposed'],r['leaked'],r['final'],[s for s,v in r.items() if v is False],flush=True)
  b.close()

