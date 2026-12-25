from workflow import *
from collections import Counter
def trial(tab,name,r):
 c=cfg[name]
 p=tab()
 p.wait_for_timeout(680)
 interact(p,'home',name)
 def order(p):
  return p.locator(c['titles']).evaluate_all("es=>es.map(e=>(e.value??e.innerText).trim())")
 def check(p,k):
  if 'orderTab' in c:interact(p,'orderTab',name)
  positions=order(p)
  if 'scriptTab' in c:interact(p,'scriptTab',name)
  if 'perSegment' in c and initial[0] in order(p):
   p.locator(c['perSegment']).nth(order(p).index(initial[0])).click()
   p.wait_for_timeout(420)
  r[k]=dict(order=positions,script=confirm_method(p,name),draft=draft_value(p,name)==draft)
 if 'orderTab' in c:interact(p,'orderTab',name)
 initial=r['initial']=order(p)
 if 'scriptTab' in c:interact(p,'scriptTab',name)
 if 'chatTab' in c:interact(p,'chatTab',name)
 assert len(set(initial))>=2 and all(initial),initial
 write(p,fields(p,name)[1],draft)
 t=edit(p,name)
 write(p,t,marker)
 commit(p,name)
 check(p,'before')
 if 'orderTab' in c:interact(p,'orderTab',name)
 if 'handle' in c:
  getloc(p,'handle',name).press(c.get('keyseq',['ArrowDown'])[0])
 elif 'move' in c:interact(p,'move',name)
 else:
  a,b=[getloc(p,k,name) for k in ['source','target']]
  for el in (a,b):el.scroll_into_view_if_needed()
  a.hover()
  box=b.bounding_box()
  p.mouse.down()
  for frac in [.3,.8,.84]:
   p.mouse.move(box['x']+box['width']/2,box['y']+box['height']*frac,steps=12)
   p.wait_for_timeout(90)
  p.mouse.up()
 p.wait_for_timeout(980)
 check(p,'after')
 p.close()
 q=tab()
 q.wait_for_timeout(680)
 interact(q,'home',name)
 check(q,'opened')
 moved=r['after']['order']
 r['changed']=r['before']['order']==initial and initial!=moved and Counter(initial)==Counter(moved)
 r['persisted']=r['changed'] and r['opened']['order']==moved
 r['pass']=r['persisted'] and all(r[k]['script'] and r[k]['draft'] for k in ['before','after','opened'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name,c in cfg.items():
  if 'titles' not in c or len(sys.argv)>1 and name not in sys.argv[1:]:continue
  f=out/(name+'.html')
  dest=f.with_suffix('.rundown')
  if dest.exists():continue
  matches(f)
  with application(b,f,1280) as (tab,errors):
   r=dict(source=sha(f.read_bytes()),errors=errors)
   try:trial(tab,name,r)
   except Exception as ex:r['issue']=repr(ex)[:230]
   dest.write_text(json.dumps(r))
   print(name,r.get('changed'),r.get('pass'),r.get('issue'),flush=True)
 b.close()
