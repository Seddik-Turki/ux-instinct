from navigation import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  dst=f.with_suffix('.reach')
  if dst.exists() or not f.with_suffix('.json').exists():continue
  matches(f)
  with application(b,f,390) as (tab,errors):
   p=setup(tab)
   q=p.locator('button,[role=button]').filter(has_text=re.compile('shel',re.I)).first
   if not q.count():q=p.get_by_text(re.compile('^shel',re.I)).first
   d=dict(errors=errors)
   try:
    d['start']=q.bounding_box(timeout=2600)
    d['scrollers']=q.evaluate("""e=>{let r=[];for(;e;e=e.parentElement)if(e.scrollWidth>e.clientWidth+1)r.push([e.tagName,getComputedStyle(e).overflowX,e.clientWidth,e.scrollWidth]);return r}""")
    a=coordinates(p)
    q.click(timeout=3200)
    p.wait_for_timeout(350)
    d['end']=q.bounding_box()
    d['visible']=q.evaluate('e=>{const r=e.getBoundingClientRect();return r.left>=-1&&r.right<=innerWidth+1&&r.top>=-1&&r.bottom<=innerHeight+1}')
    c=key(p,'ArrowLeft')
    d['onlyShelf']=a[:2]==c[:2] and c[2][0]<a[2][0]
    p.screenshot(path=f.with_suffix('.shelf.jpg'),quality=88)
   except Exception as exc:d['issue']=repr(exc)[:160]
   dst.write_text(json.dumps(d))
   print(f.stem,d.get('scrollers'),d.get('visible'),d.get('onlyShelf'),d.get('issue'),flush=True)
 b.close()

