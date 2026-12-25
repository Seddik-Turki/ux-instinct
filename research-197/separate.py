from workflow import *
exec(get(root/'interleave.py').split('with sync_playwright()')[0])
name='show2-sol-nudge'
f=out/(name+'.html')
matches(f)
original=fields
def fields(p,name):
 n,m=original(p,name)
 if not split:return n,m
 doc=p.frame_locator('iframe:visible').first
 if not doc.locator('#localTest').count():
  n.evaluate("""e=>{
   const box=e.getBoundingClientRect(), i=document.createElement('iframe')
   i.id='localTest';i.title='Wall label';i.style.cssText='border:none;display:block;width:'+box.width+'px;height:'+box.height+'px'
   e.before(i)
   const d=i.contentDocument
   for(const s of document.querySelectorAll('style'))d.head.append(s.cloneNode(true))
   d.body.style.cssText='margin:0;display:block;padding:0'
   d.body.replaceChildren(e)
  }""")
 return doc.frame_locator('#localTest').locator('#prose'),m
lab=root/'lab'
lab.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for repeat in range(2):
  for split in [False,True]:
   for kind in ['keys','browser']:
    dest=lab/f'split-{repeat}-{int(split)}-{kind}.json'
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors,source=sha(f.read_bytes()))
     try:trial(tab,name,r,kind)
     except Exception as e:r['issue']=repr(e)
     dest.write_text(json.dumps(r))
     print(split,kind,r.get('pass'),r.get('issue'),flush=True)
 b.close()
