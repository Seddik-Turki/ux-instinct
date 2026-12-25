from harness import *
import time
one='Cedar 418'
two='Willow 792'
def field(p):return p.locator('textarea:visible').first
def act(p,label):return p.get_by_role('button',name=re.compile('^'+label+r'\b',re.I)).first
def room(p,label):
 act(p,label).click()
 p.wait_for_timeout(170)
def send(p):
 x=act(p,'Send')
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
def keyboard(tab,r,w):
 p=tab()
 field(p).fill(one)
 field(p).press('Shift+Enter')
 r['line']=field(p).input_value()==one+'\n' and not snap(p)['one']
 field(p).fill(one)
 field(p).evaluate("""e=>e.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',isComposing:true,bubbles:true,cancelable:true}))""")
 p.wait_for_timeout(200)
 r['ime']=not snap(p)['one'] and field(p).input_value()==one
 field(p).fill(two)
 field(p).press('Enter')
 p.wait_for_timeout(350)
 a=r['after']=snap(p)
 r['enter']=a['two']==1 and not a['draft']
def shared(tab,r):
 p=tab()
 room(p,'Props')
 draft(p,one)
 q=tab()
 room(q,'Props')
 r['opened']=snap(q)
 r['shared']=r['opened']['draft']==one
 return p,q
def duplicate(tab,r,w):
 p,q=shared(tab,r)
 if not r['shared']:return
 r['sent']=send(q)
 r['sender']=snap(q)
 q.close()
 p.bring_to_front()
 r['older']=snap(p)
 r['second']=send(p)
 r['attempt']=snap(p)
 p.close()
 z=tab()
 r['pairs']=z.evaluate('Object.entries(localStorage)')
 room(z,'Props')
 s=r['final']=snap(z)
 r['safe']=r['sender']['one']==1 and s['one']==1 and not s['draft']

def collision(tab,r,w):
 p,q=shared(tab,r)
 if not r['shared']:return
 q.bring_to_front()
 # Schedule one form submission per tab at the same wall clock deadline.
 t=q.evaluate('Date.now()+380')
 for x in [p,q]:
  x.evaluate('t=>setTimeout(()=>document.querySelector("form").requestSubmit(),Math.max(0,t-Date.now()))',t)
 p.wait_for_timeout(1500)
 r['p']=snap(p);r['q']=snap(q)
 p.close();q.close()
 z=tab()
 room(z,'Props')
 s=r['final']=snap(z)
 r['safe']=s['one']==1 and not s['draft']
def probe(f,b):
 matches(f)
 dest=f.with_suffix('.extra')
 if dest.exists():return
 data={}
 for test in [duplicate,collision]:
  r=data[test.__name__]={}
  with application(b,f,1280) as (tab,errors):
   r['errors']=errors
   try:test(tab,r,1280)
   except Exception as exc:r['review']=str(exc)[:180]
 print(f.name,[(k,v.get('shared'),v.get('safe'),v.get('review')) for k,v in data.items()],flush=True)
 dest.write_text(json.dumps(data,indent=2))
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for k,m,a in plan:
   f=out/(k+'-'+m.split('-')[-1]+'-'+a+'.html')
   deadline=time.monotonic()+430
   while not f.with_suffix('.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(3)
   if f.exists():probe(f,b)
  b.close()
