from overlap import *
class Resume:
 def __init__(self,edge,state):
  self.edge=edge
  self.state=state
 def new_context(self,**options):return self.edge.new_context(storage_state=self.state,**options)
def close(p):
 ctx=p.context
 p.close()
 origins=ctx.storage_state()['origins']
 assert len(origins)==1 and origins[0]['origin']=='https://trial.invalid'
 return {'cookies':[],'origins':[dict(origin=origins[0]['origin'],localStorage=origins[0]['localStorage'])]}
def run(edge,name):
 f=item(name)
 verify(f)
 t.cfg=cfg[name]
 problems=[]
 with application(edge,f,1280) as (tab,errors):
  p=t.start(tab)
  for i,marker in enumerate([a,b]):
   if i:t.go(p,1)
   t.prepend(p,'msg',marker)
   t.wait(p,900)
   assert t.msg(p).input_value()==marker
  p.reload()
  t.wait(p,640)
  live=[]
  for i in (0,1):
   t.go(p,i)
   live.append(t.msg(p).input_value())
  state=close(p)
  problems.extend(errors)
 for mode in ['restart','clear']:
  pairs=[[x['name'],x['value']] for x in state['origins'][0]['localStorage']]
  with application(Resume(edge,state),f,1280) as (tab,errors):
   p=tab()
   t.wait(p,540)
   views=[]
   for i in (0,1):
    t.go(p,i)
    views.append(snap(p))
   drafts=[v[1] for v in views]
   expected=[a,b] if mode=='restart' else ['',b]
   r=dict(saved=pairs,views=views,errors=problems+errors,sameTab=live,stored=[any(m in v for _,v in pairs) for m in (a,b)],expected=expected,passed=drafts==expected)
   if mode=='restart':
    loaded=r['passed']
    if loaded:
     t.go(p,0)
     t.msg(p).focus()
     t.msg(p).press('Control+a')
     p.keyboard.press('Backspace')
     t.wait(p,1300)
     assert t.msg(p).input_value()==''
    state=close(p)
   else:
    r['cleared']=loaded
    if not loaded:r['passed']=None
   print(name,mode,drafts,r['passed'],r['stored'],flush=True)
   (work/'outputs'/(name+'.'+mode)).write_text(json.dumps(r))
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if name.endswith(sys.argv[1]):run(browser,name)
 browser.close()
