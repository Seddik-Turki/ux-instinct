import sys
from pathlib import Path
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-335'))
from workflow import *
def trial(tab,n,k,r,explicit=False):
 a=start(tab,n)
 t=field(a,n,k)
 initial=value(t)
 first='Lime 618 '
 newer='Rose 972 '
 write(a,t,first)
 r['first']=value(t)
 if explicit:
  save(a,n)
  field(a,n,k).click()
 a.wait_for_timeout(500)
 b=start(tab,n)
 u=field(b,n,k)
 r['shared']=value(u)==first+initial
 if not r['shared']:return
 if k=='note':
  u.fill(newer+initial)
  b.wait_for_timeout(480)
  save(b,n)
 else:act(b,n,'send')
 b.wait_for_timeout(940)
 r['other']=value(field(b,n,k))
 expected=newer+initial if k=='note' else ''
 r['accepted']=r['other']==expected and (k=='note' or first.strip() in loc(b,n,'log').inner_text())
 a.bring_to_front()
 a.wait_for_timeout(530)
 def snap(key):
  x=field(a,n,k)
  r[key]=value(x)
  if k=='chat':r.setdefault('copies',{})[key]=loc(a,n,'log').inner_text().count(first.strip())
 snap('return')
 field(a,n,k).click()
 for key,cmd in [('undo','Control+z'),('redo','Control+Shift+z')]:
  a.keyboard.press(cmd)
  a.wait_for_timeout(470)
  snap(key)
 a.close()
 b.wait_for_timeout(540)
 b.close()
 p=start(tab,n)
 r['fresh']=value(field(p,n,k))
 if k=='chat':r['freshCopies']=loc(p,n,'log').inner_text().count(first.strip())
 r['visible']=r['return']==expected
 r['stable']=all(r[key]==expected for key in ['return','undo','redo'])
 r['durable']=r['fresh']==expected and (k=='note' or r['freshCopies']==1)
 r['ok']=r['accepted'] and r['stable'] and r['durable'] and (k=='note' or all(v==1 for v in r['copies'].values()))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sorted(cfg):
  if len(sys.argv)>1 and sys.argv[1]!=n:continue
  f=out/(n+'.html')
  for mode in ['chat','note','saved']:
   k='note' if mode=='saved' else mode
   dest=lab/(n+'.'+mode+'.json')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(name=n,field=mode,source=matches(f)['output'],errors=errors)
    try:trial(tab,n,k,r,mode=='saved')
    except Exception as e:r['issue']=repr(e)[:230]
    dest.write_text(json.dumps(r))
    print(n,k,*[r.get(key) for key in ['shared','accepted','visible','stable','durable','ok','issue']],flush=True)
 b.close()
