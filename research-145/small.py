from exercise import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for name in cfg:
  if cfg[name].get('startupError'):continue
  f=out/(name+'.html')
  matches(f)
  with application(b,f,390) as (tab,errors):
   p=tab()
   for width in [390,360,320]:
    p.set_viewport_size(dict(width=width,height=820))
    p.wait_for_timeout(540)
    r=p.evaluate("""()=>({extra:document.documentElement.scrollWidth-innerWidth,off:[...document.querySelectorAll('button,input,textarea,iframe,[role=switch]')].filter(e=>{let b=e.getBoundingClientRect();return b.width>10&&b.right>innerWidth+1}).map(e=>[e.id||e.className,Math.round(e.getBoundingClientRect().right-innerWidth)])})""")
    r.update(name=name,width=width)
    rows.append(r)
    if r['extra']>1:
     p.screenshot(path=f.with_suffix('.narrow'+str(width)+'.png'))
     print(name,width,r['extra'],r['off'][:2],flush=True)
  Path('narrow.json').write_text(json.dumps(rows))
 b.close()
