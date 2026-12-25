from transfer import *
s=get(here/'transfer.py').split("if __name__")[0].replace("  r['steps'].append", """  r.setdefault('detail',[]).append(dict(screen=label,amber=v.count(first),violet=v.count(second),otherEssay=not chat and (a in v if label=='Second' else b in v),prefix=v[:36]))
  r['steps'].append""")
exec(s)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  for mode in modes:
   path=here/(name+'.detail.'+mode)
   if path.exists():continue
   f=here/(name+'.one.'+mode)
   if not f.exists() or read(f).get('pass') or read(f).get('issue'):continue
   app=out/(name+'.html')
   with application(b,app,1280) as (tab,errors):
    r=dict(source=matches(app)['output'],errors=errors)
    try:run(tab,name,r,mode)
    except Exception as e:r['issue']=repr(e)[:195]
    path.write_text(json.dumps(r))
    print(name,mode,r.get('issue'),flush=True)
 b.close()
