from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-303'))
from choices import *
def trial(tab,name,k,variant,d,s,r):
 p=tab()
 p.add_init_script("(()=>{if(window!==top)return;localStorage.clear();for(const [key,v] of "+json.dumps(d['pairs'])+")localStorage.setItem(key,v)})()")
 p.reload(timeout=17000)
 p.wait_for_timeout(850)
 p.set_default_timeout(4500)
 act(p,name,'home')
 target=s['steps'][0]['target']
 step=dict(target=target)
 recover(p,name,k,step)
 r['choice']=step.get('selected')==target+d['initial']
 if not r['choice']:return
 expected=step['selected']
 if variant=='edited':
  t=field(p,name,k)
  t.focus()
  t.press('Control+End')
  p.keyboard.insert_text(' Linen 604')
  expected+=' Linen 604'
  assert value(t)==expected
 p.wait_for_timeout(380)
 p.close()
 p=start(tab,name)
 t=field(p,name,k)
 r['opened']=value(t)
 r['preferred']=r['opened']==expected
 r['sent']=k=='chat' and any(tag.strip() in loc(p,name,'log').inner_text() for tag in labels)
 for key,tag,want in [('alternative',step['before'][:10],step['before']),('selected',target,expected)]:
  t=field(p,name,k)
  if value(t)==want:r[key]=True
  else:
   q=dict(target=tag)
   recover(p,name,k,q)
   r[key]=q.get('selected')==want
 r['both']=r['alternative'] and r['selected'] and not r['sent']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sorted(cfg):
  for k in ['note','chat']:
   src=folder/(name+'.'+k+'.json')
   d=read(src)
   s=read(src.with_suffix('.choice'))
   f=out/(name+'.html')
   assert d['source']==matches(f)['output'] and s['seed']==sha(src.read_bytes())
   for variant in ['unchanged','edited']:
    dest=lab/(name+'.'+k+'.'+variant+'.json')
    if dest.exists():continue
    if not s['ok']:
     dest.write_text(json.dumps(dict(name=name,k=k,variant=variant,source=d['source'],choice=False,excluded='no original recovery choice')))
     continue
    with application(b,f,1280) as (tab,errors):
     r=dict(name=name,k=k,variant=variant,source=d['source'],errors=errors)
     try:trial(tab,name,k,variant,d,s,r)
     except Exception as e:r['issue']=repr(e)[:250]
     dest.write_text(json.dumps(r))
     print(name,k,variant,r.get('preferred'),r.get('both'),r.get('issue'),flush=True)
 b.close()
