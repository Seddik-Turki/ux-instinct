from transfer import *
from preview import preview
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if not name.endswith('nudge'):continue
  dest=here/(name+'.sandbox')
  if dest.exists():continue
  f=out/(name+'.html')
  code=preview(f).replace('__SAVED__','[]')
  p=b.new_page(viewport=dict(width=1280,height=860))
  p.context.set_offline(True)
  p.set_default_timeout(4700)
  p.route('**/*',lambda r:r.fulfill(body='<iframe style="width:1250px;height:820px" sandbox="allow-scripts allow-forms"></iframe>',content_type='text/html') if r.request.url=='https://trial.invalid/' else r.abort())
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:135]))
  p.goto('https://trial.invalid/')
  p.locator('iframe').evaluate('(e,text)=>e.srcdoc=text',code)
  p.wait_for_timeout(920)
  fr=p.frame_locator('iframe').first
  r=dict(errors=errors)
  try:
   t=getloc(fr,'chat',name)
   t.click()
   p.keyboard.insert_text(first)
   getloc(fr,'other',name).click()
   p.wait_for_timeout(720)
   t.click()
   p.keyboard.insert_text(second)
   r['steps']=[t.input_value()]
   for k in ['Control+z']*2+['Control+Shift+z']*2:
    p.keyboard.press(k)
    p.wait_for_timeout(270)
    r['steps'].append(t.input_value())
   getloc(fr,'home',name).click()
   p.wait_for_timeout(520)
   r['steps'].append(t.input_value())
   r['match']=r['steps']==['' if a[1]=='Original' else a[1] for a in read(here/(name+'.one.chatkeys'))['steps'][:6]]
  except Exception as e:r['issue']=repr(e)[:130]
  print(name,r,flush=True)
  dest.write_text(json.dumps(r))
  p.close()
 b.close()
