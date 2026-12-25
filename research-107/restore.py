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
 if name.endswith('compact'):
  sol='sol' in name
  click('#moon-versions' if sol else 'button.versionsBtn:visible')
  options=p.locator('#versions-list button' if sol else '#versions button')
  preview=p.locator('#version-preview' if sol else '#preview')
  action='#restore-version' if sol else '#restore'
  fallback=None
  for i in range(options.count()):
   options.nth(i).click()
   if preview.text_content()==original:break
   if p.locator(action).is_enabled() and fallback is None:fallback=i
  else:
   assert fallback is not None
   options.nth(fallback).click()
  click(action)
 elif name=='cue-astra-recoverable':
  click('#history')
  for i in range(p.locator('#list option').count()):
   p.select_option('#list',index=i)
   if p.locator('#preview').text_content()==original:break
  else:raise AssertionError('No original preview')
  click('#restore')
 elif name=='cue-sol-recoverable':
  click('#history-moon')
  options=p.locator('#versionList button')
  for entry in options.all():
   entry.click()
   if p.locator('#versionPreview').text_content()==original:break
  else:options.first.click()
  click('#restoreVersion')
 elif name=='cue-astra-control':
  click('#snapshot')
  if not p.locator('#versionList button').first.is_visible():click('#historyTitle')
  p.locator('#versionList button').last.click()
  click('#restore')
 elif name=='cue-sol-control':
  click('#versions-button')
  click('button:visible:enabled:text-is("Restore")')
  click('#close-versions')
 elif name=='cue-sol-bound':
  click('button.history-toggle:visible')
  click('button:visible:text-is("View")')
  click('#restoreVersion')
 elif name=='cue-sol-durable':
  click('button.versions:visible')
  click('button:visible:text-is("Restore")')
 else:
  click('button.version:visible' if 'durable' in name else '#versions')
  r['preview']=original in p.locator('dialog pre').all_text_contents() and edited in p.locator('dialog pre').all_text_contents()
  r['restoreAvailable']=False
  r['saved']=t.saved(p)
  r['moon']=snap(p)
  return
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
