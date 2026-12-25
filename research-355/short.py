from rotate import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n,c in cfg.items():
  if len(sys.argv)>1 and not any(x in n for x in sys.argv[1:]):continue
  f=out/(n+'.html')
  dest=f.with_suffix('.short')
  if dest.exists() or c.get('broken'):continue
  with application(b,f,1280) as (tab,errors):
   p=tab()
   p.set_viewport_size(dict(width=736,height=375))
   p.wait_for_timeout(610)
   r=dict(source=matches(f)['output'],errors=errors)
   try:
    top(p,n)
    r['before']=view(p,n,'before',out/(n+'.short.before.jpg'))
    p.locator('canvas:visible').first.evaluate("c=>c.scrollIntoView({block:'center',behavior:'instant'})")
    p.wait_for_timeout(220)
    r['centered']=view(p,n,'centered',out/(n+'.short.centered.jpg'))
    m=r['centered']['blue']
    r['grip']=bool(m and p.evaluate("([x,y])=>document.elementFromPoint(x,y)?.tagName==='CANVAS'",m['grip']))
    r['wide']=p.evaluate('document.documentElement.scrollWidth>innerWidth+1')
   except Exception as e:r['issue']=str(e)[:145]
   dest.write_text(json.dumps(r))
   print(n,r.get('grip'),r.get('wide'),r.get('issue'),flush=True)
 b.close()
