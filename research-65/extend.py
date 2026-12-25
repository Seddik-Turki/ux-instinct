from extension import *
rev=root/'revision'
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for d in [out,rev]:
   for m in ['sol','astra']:
    f=d/f'folio2-{m}-guided.html'
    dest=f.with_suffix('.extension')
    if dest.exists():continue
    until=time.monotonic()+410
    while not f.with_suffix('.json').exists():
     if time.monotonic()>until:raise TimeoutError
     time.sleep(3)
    matches(f)
    data={}
    for test in [retired,changed,fault] if d==rev else [retired]:
     r=data[test.__name__]={}
     with application(b,f,1280) as (tab,errors):
      r['errors']=errors
      try:test(tab,r,1280)
      except Exception as e:r['review']=str(e)[:200]
     print(d.name,f.stem,test.__name__,{k:v for k,v in r.items() if type(v)==bool or k in ['errors','review']},flush=True)
    if d==rev:
     data['checks']=suite(b,f,[selection,caret,headline,pointer,filing])
    dest.write_text(json.dumps(data,indent=2))
  b.close()
