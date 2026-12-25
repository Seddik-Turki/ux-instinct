from overlap import *
def sendcase(tab,r,mode):
 p=t.start(tab)
 q=t.start(tab)
 t.prepend(p,'msg',a)
 t.wait(p,600)
 x=t.msg(q)
 x.focus()
 x.press('Control+a')
 q.keyboard.insert_text(b)
 t.wait(q,1200)
 r['before']=[t.msg(z).input_value() for z in (p,q)]
 if r['before']==[a,b]:
  btn=t.elem(p,'send')
  if mode=='key':
   t.msg(p).focus()
   for _ in range(6):
    p.keyboard.press('Tab')
    t.wait(p,160)
    if btn.evaluate("e=>document.activeElement===e"):break
   r['reached']=btn.evaluate("e=>document.activeElement===e")
   r['onFocus']=t.msg(p).input_value()
   if r['reached'] and r['onFocus']==a:p.keyboard.press('Space')
  else:btn.click(delay=125)
  t.wait(p,1000)
  r['live']=snap(p)
 p.close()
 q.close()
 z=tab()
 t.go(z,0)
 r['moon']=snap(z)
 r['saved']=t.saved(z)
 r['pass']=r['moon'][1:]==[b,1,0]
def composition(tab,r,k):
 p=t.start(tab)
 x=t.elem(p,k)
 x.focus()
 x.press('Control+Home')
 initial=x.input_value()
 cd=p.context.new_cdp_session(p)
 cd.send('Input.imeSetComposition',dict(text='みなと',selectionStart=3,selectionEnd=3))
 t.wait(p,1150)
 r['preedit']=x.input_value()=='みなと'+initial
 r['private']=not any('みなと' in v for _,v in t.saved(p))
 cd.send('Input.insertText',dict(text='港'))
 t.wait(p,1000)
 r['committed']=x.input_value()=='港'+initial
 r['focus']=x.evaluate("e=>e===document.activeElement")
 r['held']=any('港' in v for _,v in t.saved(p))
 r['saved']=t.saved(p)
 p.close()
 z=tab()
 t.go(z,0)
 r['reopened']=t.elem(z,k).input_value()=='港'+initial
 r['pass']=all(r[k] for k in ['preedit','private','committed','focus','held','reopened'])
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if not name.endswith(sys.argv[1]):continue
  t.cfg=cfg[name]
  f=item(name)
  verify(f)
  for mode in ['click','key','note','msg']:
   dest=work/'outputs'/(name+'.'+mode)
   if dest.exists():continue
   with application(browser,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:(sendcase if mode in ['click','key'] else composition)(tab,r,mode)
    except Exception as e:r['issue']=repr(e)[:140]
    dest.write_text(json.dumps(r))
    print(name,mode,{k:v for k,v in r.items() if k!='saved'},flush=True)
 browser.close()
