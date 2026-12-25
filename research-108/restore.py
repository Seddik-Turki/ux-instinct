from overlap import *
dest=work/'outputs'
def trial(tab,name,r,mode):
 p=t.start(tab)
 original=t.note(p).input_value()
 t.prepend(p,'note',a+' ')
 t.prepend(p,'msg',b)
 t.wait(p,1550)
 edited=a+' '+original
 assert t.text(p)==[edited,b]
 r['initial']=snap(p)
 p.on('dialog',lambda dlg:dlg.accept())
 def click(sel):
  p.locator(sel).first.click(timeout=2500)
  t.wait(p,380)
 from versions import browse
 texts=browse(p,name,original)
 r['choices']=[x[:30] for x in texts]
 t.wait(p,900)
 restored=t.note(p).input_value()
 r['restoreAvailable']=True
 r['changed']=restored!=edited and bool(restored)
 r['original']=restored==original
 r['draft']=t.msg(p).input_value()==b
 r['restored']=snap(p)
 r['editedFull']=edited
 r['restoredFull']=restored
 if mode=='undo':
  t.note(p).press('Control+z')
  t.wait(p,600)
  r['undo']=t.text(p)==[edited,b]
  r['undone']=snap(p)
  if r['undo']:
   t.note(p).press('Control+Shift+z')
   t.wait(p,720)
   r['redo']=t.text(p)==[restored,b]
 p.close()
 q=tab()
 t.go(q,0)
 r['saved']=t.saved(q)
 r['moon']=snap(q)
 r['kept']=t.text(q)==[restored,b]
 r['storedPrevious']=any(edited in v or json.dumps(edited,ensure_ascii=False)[1:-1] in v for _,v in r['saved'])
 t.go(q,1)
 r['glass']=snap(q)
 r['separate']=a not in t.note(q).input_value() and not t.msg(q).input_value()
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if not name.endswith(sys.argv[1]):continue
  f=item(name)
  verify(f)
  t.cfg=cfg[name]
  for mode in ['restore','undo']:
   if mode=='undo' and name in ('cue-astra-bound','cue-astra-durable'):continue
   file=dest/(name+'.'+mode)
   if file.exists():continue
   with application(browser,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:trial(tab,name,r,mode)
    except Exception as exc:r['issue']=repr(exc)[:160]
    print(file.name,{k:v for k,v in r.items() if type(v)==bool or k in ['issue','errors']},flush=True)
    file.write_text(json.dumps(r))
 browser.close()
