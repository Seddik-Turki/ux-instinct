from overlap import *
def intervene(tab,r):
 p=t.start(tab)
 q=t.start(tab)
 t.prepend(p,'msg',a)
 t.wait(p,850)
 x=t.msg(q)
 x.focus()
 x.press('Control+a')
 r['before']=[snap(v) for v in [p,q]]
 assert t.msg(p).input_value()==a
 btn=t.elem(p,'send')
 btn.scroll_into_view_if_needed()
 box=btn.bounding_box()
 p.evaluate("""()=>{window.tr=[];for(let k of ['pointerdown','pointerup','click','storage'])addEventListener(k,e=>tr.push([k,performance.now(),k==='storage'?e.newValue?.includes('Opal 942'):e.target.closest('button')?.innerText]),true)}""")
 p.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
 p.mouse.down()
 x.fill(b)
 t.wait(q,900)
 r['during']=[snap(v) for v in [p,q]]
 p.mouse.up()
 t.wait(p,1000)
 r['event']=p.evaluate('tr')
 r['after']=snap(p)
 p.close()
 q.close()
 z=tab()
 t.go(z,0)
 r['moon']=snap(z)
 r['saved']=t.saved(z)
 trace=r['event']
 r['valid']=bool(trace and trace[0][0]=='pointerdown' and any(e[0]=='storage' and e[2] for e in trace[:next((i for i,e in enumerate(trace) if e[0]=='pointerup'),0)]))
 r['correct']=r['moon'][1:]==[b,1,0]
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if not name.endswith(sys.argv[1]):continue
  f=item(name)
  verify(f)
  t.cfg=cfg[name]
  dest=work/'outputs'/(name+'.intervene')
  if dest.exists():continue
  with application(browser,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:intervene(tab,r)
   except Exception as ex:r['issue']=repr(ex)[:130]
   dest.write_text(json.dumps(r))
   print(name,r.get('moon'),r.get('valid'),r.get('issue'),flush=True)
 browser.close()
