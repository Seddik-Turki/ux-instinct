from exercise import *
source=get(root/'layout.py')
exec(source[:source.index('with sync_playwright()')])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError'):continue
  f=out/(name+'.html')
  matches(f)
  dest=f.with_suffix('.tiny')
  if dest.exists():continue
  results={}
  for w in [320,390]:
   with application(b,f,w) as (tab,errors):
    r=results[w]=dict(errors=errors)
    try:
     p=tab()
     p.set_default_timeout(4500)
     p.set_viewport_size(dict(width=w,height=640))
     p.wait_for_timeout(640)
     interact(p,'toggle',name)
     write(p,fields(p,name)[1],draft)
     btn=getloc(p,'send',name)
     btn.scroll_into_view_if_needed()
     p.wait_for_timeout(420)
     r['layout']=p.evaluate(check)
     box=btn.bounding_box()
     btn.evaluate("e=>e.addEventListener('click',ev=>console.log('verified-event-230759',ev.isTrusted),{once:true})")
     received=[]
     p.on("console",lambda msg:received.append(msg.text) if msg.text=='verified-event-230759 true' else None)
     p.screenshot(path=f.with_suffix('.tiny'+str(w)+'.jpg'))
     p.mouse.click(box['x']+box['width']/2,box['y']+box['height']/2)
     p.wait_for_timeout(470)
     r['click']=bool(received)
    except Exception as e:r['issue']=repr(e)[:180]
  dest.write_text(json.dumps(results))
  print(name,[(v.get('click'),v.get('layout',{}).get('hits',[])[:1],v.get('issue')) for v in results.values()],flush=True)
 b.close()
