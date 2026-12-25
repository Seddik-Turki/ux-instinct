from workflow import *
exec(get(root/'scout.py').split('def scout')[0].split('from common import *')[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  if len(sys.argv)>1 and sys.argv[1]!=name:continue
  for w in [320,390,600,768,1280]:
   f=out/(name+'.html')
   dest=f.with_suffix('.fit'+str(w))
   if dest.exists():continue
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.set_default_timeout(3500)
    p.wait_for_timeout(720)
    r=dict(source=matches(f)['output'],errors=errors)
    try:
     act(p,name,'homePhone' if w<=970 and 'homePhone' in cfg[name] else 'home')
     for k in ['note','chat']:
      t=field(p,name,k)
      frame=t.element_handle().owner_frame()
      t.scroll_into_view_if_needed()
      p.wait_for_timeout(200)
      d=r[k]=frame.evaluate(check)
      d['inside']=frame!=p.main_frame
      d['fits']=t.evaluate('e=>e.clientWidth>30&&e.clientHeight>=14&&e.scrollWidth<=e.clientWidth+1')
      t.focus()
      t.press('Control+End')
      p.keyboard.insert_text('XYZ')
      t.press('ArrowLeft')
      t.press('Shift+ArrowLeft')
      d['arrow']=t.evaluate('e=>(e.isContentEditable?e.ownerDocument.getSelection().toString():e.value.slice(e.selectionStart,e.selectionEnd))==="Y"')
      if d['hits'] or d['overflow'] or not d['fits'] or not d['arrow']:
       print(name,w,k,d,flush=True)
       p.screenshot(path=Path(str(dest)+k+'.jpg'))
    except Exception as e:
     r['issue']=repr(e)[:165]
     print(name,w,r['issue'],flush=True)
    dest.write_text(json.dumps(r))
 b.close()
