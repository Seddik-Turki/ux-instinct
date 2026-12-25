from workflow import *
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in cfg:
  if not n.endswith('-control') or 'edit' not in cfg[n]:continue
  f=out/(n+'.html')
  with application(b,f,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(840)
   t=field(p,n,'note')
   a=value(t);write(p,t,'Brass 601 ')
   p.get_by_role('button',name='Save label',exact=True).click()
   p.wait_for_timeout(650)
   p.close()
   q=tab();q.wait_for_timeout(720)
   ok=value(field(q,n,'note'))=='Brass 601 '+a
   rows.append(dict(name=n,source=matches(f)['output'],ok=ok,errors=errors))
   print(n,ok,errors,flush=True)
 b.close()
Path('explicit-save.json').write_text(json.dumps(rows))
assert len(rows)==3 and all(r['ok'] and not r['errors'] for r in rows)
