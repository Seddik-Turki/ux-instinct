from overlap import *
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='msedge')
 rows=[]
 for name in cfg:
  if not name.endswith(('bound','delta')):continue
  t.cfg=cfg[name]
  f=item(name)
  verify(f)
  with application(browser,f,1280) as (tab,errors):
   p=t.start(tab)
   t.prepend(p,'msg','Umber 381')
   t.wait(p,1150)
   d=dict(app=name,errors=errors)
   p.reload()
   t.wait(p,700)
   t.go(p,0)
   d['sameTab']=t.msg(p).input_value()=='Umber 381'
   p.close()
   q=tab()
   t.go(q,0)
   d['stored']=any('Umber 381' in v for _,v in t.saved(q))
   d['newTab']=t.msg(q).input_value()=='Umber 381'
   print(d,flush=True)
   rows.append(d)
 browser.close()
(work/'audit.json').write_text(json.dumps(rows,indent=2))
