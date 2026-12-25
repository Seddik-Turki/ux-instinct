import sys,os,json,hashlib
from pathlib import Path
home=Path(__file__).resolve().parent
study=sys.argv[1]
base=home.parent/('research-'+study)
sys.path.insert(0,str(base))
os.chdir(base)
from check import *
js=(home.parent/'research-504/visible.js').read_text()
dest=home/'checks';dest.mkdir(exist_ok=True)
with browser() as b:
 for n in cfg:
  if not n.endswith(('control','prior' if study=='488' else 'nudge')):continue
  f=out/(n+'.html');info=matches(f)
  for w in [390,680,1280]:
   fn=dest/f'{study}-{n}-{w}.json'
   if fn.exists():continue
   with application(b,f,w) as (tab,errors):
    p=tab();p.set_default_timeout(5500);p.wait_for_timeout(1100)
    r=dict(app=n,study=study,w=w,errors=errors,source=info['output'])
    def snap(k):
     stats=[fr.evaluate(js) for fr in p.frames]
     r[k]=dict(hits=sum(x['total'] for x in stats),overflow=p.evaluate('document.documentElement.scrollWidth-innerWidth'),labels=sum(x['lines'] for x in stats),controls=p.evaluate("Array.from(document.querySelectorAll('button,a[href],input,select,textarea,[role=button]')).filter(e=>{const b=e.getBoundingClientRect();return b.height>0&&b.width>0&&b.left<innerWidth&&b.right>0&&b.bottom>0&&b.top<innerHeight&&getComputedStyle(e).visibility==='visible'}).length"))
     if r[k]['hits'] or r[k]['overflow']:
      p.screenshot(path=fn.with_suffix('.'+k+'.jpg'),quality=82)
      r[k]['flags']=[(a['label'][:19],b['label'][:19]) for x in stats for a,b in x['overlap']][:8]
    snap('open')
    if study!='488':
     try:
      sample='Proof 17\nThe north entrance\nPlease confirm the time\nBefore noon'
      insert(p,n,'chat',sample);p.wait_for_timeout(690)
      r['accepted']=val(locate(p,n,'chat'))==sample
      snap('expanded')
     except Exception as ex:r['failed']=type(ex).__name__
    fn.write_text(json.dumps(r))
    print(fn.name,flush=True);p.close()
