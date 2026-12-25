import sys,re
from pathlib import Path
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from workflow import *
folder=lab/("retry"+str(n))
folder.mkdir(exist_ok=True)
def test(tab,name,r,chat):
 def start():
  p=tab()
  p.set_default_timeout(6200)
  p.wait_for_timeout(790)
  interact(p,'home',name)
  return p
 a=start()
 suffix=' Cedar 852'
 def save(p):
  if 'save' in cfg[name] and getloc(p,'save',name).is_visible():interact(p,'save',name)
  p.wait_for_timeout(930)
 if chat:
  b=start()
  t=edit(b,name)
 a.bring_to_front()
 q=edit(a,name)
 old=q.input_value()
 write(a,q,marker)
 r['first']=q.input_value()==marker+old
 save(a)
 write(a,fields(a,name)[1],draft)
 a.wait_for_timeout(950)
 r['typed']=draft_value(a,name)==draft
 if not chat:
  b=start()
  t=edit(b,name)
 b.bring_to_front()
 b.wait_for_timeout(520)
 def state(k,p,t):
  text=t.input_value(timeout=4200)
  r[k]=dict(prefix=text.startswith(marker),suffix=text.endswith(suffix),body=text.removeprefix(marker).removesuffix(suffix)==old,draft=(p.locator(cfg[name]['chat']).input_value() if cfg[name].get('autoPane') else draft_value(p,name))==draft)
 state('before',b,t)
 t.click()
 t.press('Control+End')
 b.keyboard.insert_text(suffix)
 b.wait_for_timeout(340)
 state('edited',b,t)
 b.keyboard.press('Control+z')
 b.wait_for_timeout(340)
 state('undo',b,t)
 b.keyboard.press('Control+Shift+z')
 b.wait_for_timeout(340)
 state('redo',b,t)
 save(b)
 r['notice']=b.get_by_text(re.compile(r'conflict|another tab|keep both|newer version|another window|elsewhere',re.I)).count()
 b.close()
 a.wait_for_timeout(450)
 a.close()
 c=start()
 state('final',c,edit(c,name))
 r['setup']=r['first'] and r['typed'] and r['before']['body'] and r['edited']['suffix']
 r['history']=all(r['undo'][k]==r['before'][k] and r['redo'][k]==r['edited'][k] for k in ['body','prefix','suffix'])
 r['both']=all(r['final'].values())
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge',ignore_default_args=['--disable-back-forward-cache'])
  for mode in (sys.argv[3:] or ['early','late']):
   for name in sorted(cfg):
    if len(sys.argv)>2 and sys.argv[2] not in name:continue
    path=folder/(name+'.'+mode)
    if path.exists():continue
    f=out/(name+'.html')
    with application(browser,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:test(tab,name,r,mode=='early')
     except Exception as e:r['issue']=repr(e)[:200]
     path.write_text(json.dumps(r))
     print(n,name,mode,r.get('setup'),r.get('history'),r.get('both'),r.get('issue'),flush=True)
  browser.close()

