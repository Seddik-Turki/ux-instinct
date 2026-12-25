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
def measure(tab,r):
 a=tab()
 room(a,'Props')
 toggle=switch(a)
 r['on']=toggle.inner_text()
 toggle.click()
 a.wait_for_timeout(400)
 r['off']=toggle.inner_text()
 assert r['off']!=r['on']
 draft(a,one)
 b=tab()
 room(b,'Props')
 r['shared']=field(b).input_value()==one
 r['submitted']=send(a)
 b.wait_for_timeout(250)
 draft(b,two)
 x=field(b)
 x.focus()
 x.evaluate('e=>e.setSelectionRange(6,6)')
 r['before']=snap(b)
 r['pre']=toggle.inner_text()
 if r['pre']==r['off']:toggle.click()
 b.wait_for_timeout(880)
 r['connected']=toggle.inner_text()
 r['live']=snap(b)
 r['caret']=x.evaluate('e=>[e.selectionStart,e.selectionEnd]')
 x.press('.')
 b.wait_for_timeout(470)
 r['typed']=snap(b)
 b.close()
 a.close()
 c=tab()
 c.wait_for_timeout(420)
 r['pairs']=c.evaluate('Object.entries(localStorage)')
 for name in ['Props','Sound']:
  room(c,name)
  r[name]=snap(c)
 v=r['Props']
 r.update(kept=r['live']['draft']==two,position=r['caret']==[6,6],once=v['one']==1,exact=v['draft']=='Willow. 792',private='Willow' not in v['summary'],isolated=not r['Sound']['draft'] and not r['Sound']['one'])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for k,f in files.items():
   meta=matches(f)
   dest=here/(k+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(sha=meta['output'],model=meta['model'],errors=errors)
    measure(tab,r)
    assert not errors
   dest.write_text(json.dumps(r,indent=1))
   print(k,r['submitted'],r['pre'],r['connected'],[s for s,v in r.items() if v is False],flush=True)
  b.close()

