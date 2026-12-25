from scan import *
pins=['#pinbar','#toggleBoard','#contextToggle','#schedule-toggle','#details-toggle','#details-toggle','aside.details','#board-toggle']
def check(b,i,f):
 with start(b,f) as (tab,errors):
  p=tab();p.set_default_timeout(4200);p.wait_for_timeout(750)
  d={'source':sha(f.read_bytes()),'errors':errors}
  thread=p.locator(['.messages','.thread','.feed','.thread','.thread','.thread','.thread','.thread'][i]).first
  thread.evaluate("e=>e.scrollTo({top:0,behavior:'instant'})");p.wait_for_timeout(460)
  try:
   for t in thread.locator(reaction).all():
    t.scroll_into_view_if_needed()
    p.wait_for_timeout(260)
    if not t.evaluate('e=>{let r=e.getBoundingClientRect();return e.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2))}'):continue
    def state():return t.evaluate("e=>[e.innerText.slice(-8),e.getAttribute('aria-pressed'),e.className]")
    d['before']=state()
    p.mouse.click(*center(t));p.wait_for_timeout(470)
    d['after']=state();break
  except Exception as e:d['reactionIssue']=type(e).__name__
  t=p.locator(pins[i]).first
  try:
   if i==6:t.scroll_into_view_if_needed()
   else:t.click()
   p.wait_for_timeout(600)
   p.screenshot(path=f'{i}-pins.jpg',quality=87)
   d['pins']=True
  except Exception as e:d['pinIssue']=type(e).__name__
  Path(f'{i}-access.json').write_text(json.dumps(d));print(i,d.get('before')!=d.get('after'),d.get('pins'),flush=True)
with browser() as b:
 for i,f in enumerate(files):
  try:check(b,i,f)
  except Exception as e:print(i,type(e).__name__,str(e)[:90],flush=True)
