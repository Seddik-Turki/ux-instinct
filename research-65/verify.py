from harness import *
import time
title='Clay forms 781'
story='Amber green cobalt clay'
def field(p,i):
 return p.locator(['input:not([type=hidden]):visible','textarea:visible'][i]).first
def state(p):
 return p.evaluate("""()=>{const es=[document.querySelector('input:not([type=hidden])'),document.querySelector('textarea')];return {focus:es.indexOf(document.activeElement),tag:document.activeElement.tagName,values:es.map(e=>e?.value??null),ranges:es.map(e=>e?[e.selectionStart,e.selectionEnd]:null)}}""")
def button(p,k):
 return p.get_by_role('button',name=re.compile(k,re.I)).first
def resume(p):
 wait=p.wait_for_timeout if hasattr(p,"wait_for_timeout") else p.owner.page.wait_for_timeout
 x=button(p,'continue|resume|draft')
 if x.count() and x.is_enabled():
  x.click()
  wait(200)
  option=p.get_by_role('button',name=re.compile('Clay forms 781|Untitled|Amber green',re.I))
  if option.count():
   option.first.click()
   wait(150)
  return True
 return False
def prepare(p,i=1,end=11):
 for j,v in enumerate([title,story]):
  field(p,j).fill(v)
 p.wait_for_timeout(530)
 x=field(p,i)
 x.focus()
 p.keyboard.press('Control+Home')
 for _ in range(6):p.keyboard.press('ArrowRight')
 for _ in range(end-6):p.keyboard.press('Shift+ArrowRight')
 assert state(p)['ranges'][i]==[6,end]
def reopen(tab,p,delay=550):
 if delay:p.wait_for_timeout(delay)
 p.close()
 q=tab()
 q.wait_for_timeout(270)
 return q
def trial(tab,r,i=1,end=11,delay=550):
 p=tab()
 prepare(p,i,end)
 q=reopen(tab,p,delay)
 r['loaded']=state(q)
 r['quiet']=r['loaded']['focus']==-1
 r['continued']=resume(q)
 a=r['resumed']=state(q)
 r['saved']=a['values']==[title,story]
 r['range']=a['focus']==i and a['ranges'][i]==[6,end]
 q.keyboard.type('Q')
 expected=[title,story]
 v=expected[i]
 expected[i]=v[:6]+'Q'+v[end:]
 r['replacement']=state(q)['values']==expected
def selection(tab,r,w):trial(tab,r)
def caret(tab,r,w):trial(tab,r,end=6)
def headline(tab,r,w):trial(tab,r,i=0,end=10)
def abrupt(tab,r,w):trial(tab,r,delay=0)
def pointer(tab,r,w):
 p=tab()
 prepare(p)
 q=reopen(tab,p)
 x=field(q,1)
 if not x.count() or x.input_value()!=story:
  r['needResume']=True
  resume(q)
 if not x.count() or x.input_value()!=story:
  r['unavailable']=True
  return
 pos=x.evaluate("e=>{const s=getComputedStyle(e);return {x:parseFloat(s.paddingLeft)+2,y:parseFloat(s.paddingTop)+10}}")
 x.click(position=pos)
 q.wait_for_timeout(310)
 a=r['placed']=state(q)
 q.keyboard.type('Q')
 r['honored']=a['focus']==1 and state(q)['values']==[title,'Q'+story]
def failed(tab,r,w):
 p=tab()
 field(p,1).fill(story)
 x=button(p,'file entry')
 if x.is_enabled():x.click()
 q=reopen(tab,p)
 resume(q)
 r['kept']=state(q)['values'][1]==story
def filing(tab,r,w):
 p=tab()
 prepare(p)
 p.wait_for_timeout(400)
 p.on('dialog',lambda d:d.accept())
 button(p,'file entry').click()
 p.wait_for_timeout(650)
 r['after']=state(p)
 q=reopen(tab,p)
 r['fresh']=state(q)
 resume(q)
 r['next']=state(q)
 r['empty']=r['next']['values']==['','']
 a=button(q,'archive')
 if a.count():a.click();q.wait_for_timeout(300)
 body=q.locator('body').inner_text()
 r['excerpt']=body[:300]
 r['once']=body.lower().count(title.lower())==1
tests=[selection,caret,headline,abrupt,pointer,failed,filing]
def run(f,b):
 dest=f.with_suffix('.checked')
 if dest.exists():return
 data=suite(b,f,tests)
 dest.write_text(json.dumps(data,indent=2))
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for k,m,a in plan:
   f=out/(k+'-'+m.split('-')[-1]+'-'+a+'.html')
   until=time.monotonic()+410
   while not f.with_suffix('.json').exists():
    if time.monotonic()>until:raise TimeoutError(f.name)
    time.sleep(3)
   if not f.exists():continue
   print('Verify',f.name,flush=True)
   run(f,b)
  b.close()
