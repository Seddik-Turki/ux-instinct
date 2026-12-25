from navigation import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sys.argv[1:]:
  f=out/(n+'.html')
  matches(f)
  dst=f.with_suffix('.navigation')
  assert 'issue' in read(dst)
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   examine(tab,f,r)
   assert not errors
   dst.write_text(json.dumps(r))
   print(n,r['moved'],r['feedback'])
 b.close()
