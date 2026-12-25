from check import *
folder=root/'panels';folder.mkdir(exist_ok=True)
stages={'start':'1 · Initial pose','hold':'1 · Drag without releasing','before':'2 · Focus panel','remote':'2 · Press Right','resume':'1 · Return','late':'1 · Move five pixels','release':'1 · Release','reopen':'Reopen'}
def run_case(b,n):
 f=out/(n+'.html');path=folder/f'{n}.json'
 if path.exists():return
 spec=grips[n]['first']
 r=dict(source=matches(f)['output'],spec=spec)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.set_default_timeout(6200);p.wait_for_timeout(910);return p
  def snap(p,k):
   p.wait_for_timeout(620)
   r[k]=dict(angles=angles(p,n),image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=75)),hidden=p.evaluate('document.hidden'))
  try:
   a=visit();c=visit();a.bring_to_front();ready(a,n);snap(a,'start')
   a.evaluate("""()=>{window.history475=[];for(const k of ['pointerdown','pointermove','pointerup','pointercancel','visibilitychange'])addEventListener(k,e=>history475.push([k,e.isTrusted,document.hidden,e.buttons,e.clientX,e.clientY]),true)}""")
   gesture(a,spec,False);snap(a,'hold')
   c.bring_to_front();c.wait_for_timeout(450)
   t=locate(c,n,'adjust')
   c.evaluate("window.keys475=[];addEventListener('keydown',e=>keys475.push([e.key,e.isTrusted,document.hidden]),true)")
   for i in range(32):
    c.keyboard.press('Tab');c.wait_for_timeout(90)
    if t.evaluate('e=>e===document.activeElement'):break
   r['tabbed']=t.evaluate('e=>e===document.activeElement')
   if not r['tabbed']:t.focus()
   r['focused']=t.evaluate('e=>e===document.activeElement')
   snap(c,'before');c.keyboard.press('ArrowRight');snap(c,'remote')
   r['keys']=c.evaluate('keys475')
   a.bring_to_front();snap(a,'resume')
   x,y,dx,dy=spec;a.mouse.move(x+dx+5,y+dy);snap(a,'late')
   a.mouse.up();snap(a,'release');r['events']=a.evaluate('history475')
   c.close();a.close();q=visit();snap(q,'reopen');q.close()
  except Exception as exc:r['issue']=str(exc)[:410] or type(exc).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,r.get('issue') or [r[k]['angles'][0] for k in stages],flush=True)
def options():
 return '<optgroup label="Interrupted panel drag">'+''.join(f'<option value="panel.{k}">{desc}</option>' for k,desc in stages.items())+'</optgroup>'
def inspect_case(f):
 n=f.stem;path=folder/(n+'.json');r=read(path)
 assert r['source']==matches(f)['output'] and r['spec']==grips[n]['first']
 assert r['keys'][-1]==['ArrowRight',True,False]
 assert all(k==['Tab',True,False] for k in r['keys'][:-1])
 events=iter(r['events'])
 for kind,h,b in [('pointerdown',False,1),('pointermove',False,1),('visibilitychange',True,None),('visibilitychange',False,None),('pointermove',False,1),('pointerup',False,0)]:
  assert any(ev[:4]==[kind,True,h,b] for ev in events),(path,kind)
 pics={}
 for k in stages:
  a=r[k];p=path.with_suffix('.'+k+'.jpg')
  assert not a['hidden'] and sha(p.read_bytes())==a['image']
  x,y=a['angles'];pics['panel.'+k]=(p,f'Left {x:g}° · Right {y:g}°')
 start=r['start']['angles'];target=r['remote']['angles']
 result=dict(app=n,drag=r['hold']['angles'][0]!=start[0],stable=all(r[k]['angles'][1]==start[1] for k in stages),tabbed=r['tabbed'],focus=r['focused'],clean=r['before']['angles']==start,step=target[0]!=r['before']['angles'][0],distinct=target!=r['hold']['angles'] and target!=start,errors=len(r['errors']))
 for k in ['resume','late','release','reopen']:result[k]=r[k]['angles']==target
 return pics,result
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:run_case(b,n)
