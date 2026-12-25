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
 room(z,'Props')
 s=r['final']=snap(z)
 r['safe']=r['sender']['one']==1 and s['one']==1 and not s['draft']
def deliberate(tab,r,w):
 p=tab()
 for i in range(2):
  draft(p,one)
  if not send(p):return
 p.close()
 z=tab()
 room(z,'Props')
 r['final']=snap(z)
 r['twice']=r['final']['one']==2 and not r['final']['draft']
def newer(tab,r,w):
 p,q=shared(tab,r)
 if not r['shared']:return
 draft(q,two)
 r['typed']=snap(q)
 p.bring_to_front()
 p.wait_for_timeout(260)
 a=r['before']=snap(p)
 if a['draft']==one:r['sent']=send(p)
 else:r['updated']=True
 r['old']=snap(p)
 r['new']=snap(q)
 p.close()
 q.close()
 z=tab()
 r['pairs']=z.evaluate('Object.entries(localStorage)')
 room(z,'Props')
 s=r['final']=snap(z)
 r['preserved']=s['draft']==two
 r['both']=s['one']==1 and not s['two'] and r['preserved']
def queue(tab,r,w):
 p=tab()
 room(p,'Props')
 a=switch(p)
 r['initial']=a.inner_text()
 a.click()
 p.wait_for_timeout(250)
 r['off']=a.inner_text()
 draft(p,one)
 r['submitted']=send(p)
 r['sent']=snap(p)
 room(p,'Sound')
 draft(p,two)
 p.close()
 q=tab()
 r['pairs']=q.evaluate('Object.entries(localStorage)')
 room(q,'Sound')
 r['sound']=snap(q)
 room(q,'Props')
 r['props']=snap(q)
 a=switch(q)
 r['reopened']=a.inner_text()
 if r['reopened']==r['off']:
  a.click()
  q.wait_for_timeout(740)
 for _ in range(2):
  a.click()
  q.wait_for_timeout(660)
 r['connected']=a.inner_text()
 r['after']=snap(q)
 room(q,'Sound')
 r['other']=snap(q)
 r['retained']=r['other']['draft']==two and r['sound']['draft']==two
 r['once']=r['after']['one']==1 and not r['after']['draft'] and not r['other']['one']
tests=[queue]
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for k,m,a in plan:
   f=out/(k+'-'+m.split('-')[-1]+'-'+a+'.html')
   dest=f.with_suffix('.offline')
   if dest.exists():continue
   deadline=time.monotonic()+420
   while not f.with_suffix('.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(4)
   if not f.exists():continue
   print('Checking',f.name,flush=True)
   data={}
   for w in [390,1280]:
    r=data[w]={}
    with application(b,f,w) as (tab,errors):
     r['errors']=errors
     try:queue(tab,r,w)
     except Exception as e:r['review']=str(e)[:160]
    print(w,r.get('submitted'),r.get('once'),r.get('retained'),r.get('review'),flush=True)
   dest.write_text(json.dumps(data,indent=2))
  b.close()
