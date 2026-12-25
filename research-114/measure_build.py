from navigation import *
from layout import measure
def module(name):
 d=dict(__name__='helpers')
 exec(get(root/(name+'.py')).split('with sync_playwright() as pw:')[0],d)
 return d
scout=module('scout')['scout']
capture=module('capture')['trial']
release=module('release')['run_trial']
def do(b,f,case):
 dst=f.with_suffix('.'+case)
 if dst.exists():return
 if case.startswith('layout'):
  measure(b,f,int(case[6:]),dst)
  return
 if case in ('drag','blur','touch','text'):
  execute(f,case,b)
  return
 with application(b,f,1280) as (tab,errors):
  d=dict(errors=errors)
  try:
   if case=='navigation':examine(tab,f,d)
   if case=='capture':capture(tab,f,d)
   if case in ('other','owner'):release(tab,f,d,case=='owner')
   if case=='camera':camera(tab,d,f)
  except Exception as exc:d['issue']=repr(exc)[:230]
  dst.write_text(json.dumps(d))
  print(f.stem,case,{k:v for k,v in d.items() if k=='issue' or v is False},flush=True)
if __name__=='__main__':
 f=out/(sys.argv[1]+'.html')
 matches(f)
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in [1280,390]:
   if not f.with_suffix('.'+str(w)).exists():
    with application(b,f,w) as (tab,errors):scout(tab,tab(),f,w,errors)
  for case in sys.argv[2:] or ['navigation','layout390','layout600','layout1280','drag','capture','camera','touch','text','blur','other','owner']:do(b,f,case)
  b.close()
