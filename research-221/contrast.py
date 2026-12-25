from pair import *
source=get(lab.parent/'research-218/overlay.py')
exec(source[source.index('def lum'):source.index('with sync_playwright')])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name,css in patches.items():
  f=out/(name+'.html')
  dst=lab/(name+'.after')
  if dst.exists():continue
  r=dict(source=matches(f)['output'],css=css)
  with application(b,f,1280) as (tab,errors):
   p=tab()
   p.wait_for_timeout(900)
   p.add_style_tag(content=css)
   p.wait_for_timeout(410)
   p.screenshot(path=lab/(name+'.jpg'),quality=90)
   for angle in ['default',*views]:
    if angle!='default':camera(p,name,angle)
    r[angle]=capture(p)
   r['errors']=errors
  dst.write_text(json.dumps(r))
  print(name,[(i['label'],i['low']) for i in r['default'] if i.get('low',0)>10],flush=True)
 b.close()
