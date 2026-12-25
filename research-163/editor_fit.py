from workflow import *
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if not name.endswith('nudge'):continue
  f=out/(name+'.html')
  matches(f)
  with application(b,f,390) as (tab,errors):
   p=tab()
   p.wait_for_timeout(700)
   t=edit(p,name)
   def measure():return t.evaluate('e=>[e.scrollHeight,e.clientHeight,e.scrollTop,getComputedStyle(e).lineHeight,getComputedStyle(e).overflowY]')
   r=dict(name=name,start=measure(),errors=errors)
   t.click()
   p.keyboard.press('Control+End')
   p.wait_for_timeout(360)
   r['end']=measure()
   r['remaining']=r['end'][0]-r['end'][1]-r['end'][2]
   rows.append(r)
   print(r,flush=True)
   Path('editor-fit.json').write_text(json.dumps(rows))
 b.close()
