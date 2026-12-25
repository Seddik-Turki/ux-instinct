from workflow import *
def probe(tab,n,r,k):
 p=tab();p.wait_for_timeout(790)
 t=field(p,n,k)
 t.click()
 p.keyboard.press('Control+Home')
 start=value(t)
 p.keyboard.insert_text('Acorn 824 ')
 p.wait_for_timeout(780)
 assert value(t)=='Acorn 824 '+start
 t.press('Control+Home')
 for _ in range(5):p.keyboard.press('ArrowRight')
 token='-END'
 t.evaluate("""e=>e.addEventListener('input',()=>{e.dataset.event='seen'},{once:true})""")
 tick=time.monotonic()
 p.keyboard.insert_text(token)
 p.close(run_before_unload=False)
 r['ms']=round((time.monotonic()-tick)*1000,2)
 q=tab();q.wait_for_timeout(710)
 field2=field(q,n,k)
 new=value(field2)
 r['exact']=new=='Acorn-END 824 '+start
 r['stale']=new=='Acorn 824 '+start
 r['missing']=new==start
 r['excerpt']=new[:18]
 r['caret']=field2.evaluate("e=>e.selectionStart")
 q.screenshot(path=out/(n+'.close-'+k+'.jpg'),quality=78)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n,c in cfg.items():
   f=out/(n+'.html')
   if len(sys.argv)>1 and not any(x in n for x in sys.argv[1:]):continue
   for k in ['note','chat']:
    dest=f.with_suffix('.close-'+k)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:probe(tab,n,r,k)
     except Exception as e:r['issue']=str(e)[:170] or type(e).__name__
     dest.write_text(json.dumps(r))
     print(n,k,{k:v for k,v in r.items() if k not in ['source','excerpt']},flush=True)
  b.close()
