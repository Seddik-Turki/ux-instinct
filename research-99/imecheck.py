from overlap import *
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 t.cfg=cfg['cue-astra-delta']
 f=item('cue-astra-delta')
 r={}
 for k in ['note','msg']:
  with application(browser,f,1280) as (tab,errors):
   p=t.start(tab)
   x=t.elem(p,k)
   x.focus()
   x.press('Control+Home')
   x.evaluate("""el=>{window.changes=[];for(let n of ['compositionstart','compositionend','input'])el.addEventListener(n,e=>changes.push([n,e.isComposing,el.value.slice(0,6)]))}""")
   cd=p.context.new_cdp_session(p)
   cd.send('Input.imeSetComposition',dict(text='みなと',selectionStart=3,selectionEnd=3))
   t.wait(p,1250)
   cd.send('Input.insertText',dict(text='港'))
   t.wait(p,1800)
   d=r[k]=dict(events=x.evaluate('el=>changes'),shown=x.input_value()[:6],stored=any('港' in v for _,v in t.saved(p)))
   t.elem(p,'note' if k=='msg' else 'msg').focus()
   t.wait(p,500)
   d['afterBlur']=any('港' in v for _,v in t.saved(p))
   p.reload()
   t.wait(p,850)
   d['afterReload']=x.input_value()[:6]
   print(k,d,errors,flush=True)
 browser.close()
(work/'imecheck.json').write_text(json.dumps(r))

