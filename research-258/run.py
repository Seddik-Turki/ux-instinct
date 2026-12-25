import sys,re
from pathlib import Path
lab=Path.cwd()
n=int(sys.argv[1])
sys.path.insert(0,str(lab.parent/f'research-{n}'))
from workflow import *
folder=lab/str(n)
folder.mkdir(exist_ok=True)
def test(tab,name,r,chat):
 def start():
  p=tab()
  p.set_default_timeout(6200)
  p.wait_for_timeout(790)
  interact(p,'home',name)
  return p
 a=start()
 t=fields(a,name)[1]
 write(a,t,draft)
 a.wait_for_timeout(940)
 r['initial']=draft_value(a,name)
 b=start()
 r['peer']=draft_value(b,name)
 a.bring_to_front()
 t.click()
 t.press('Control+a')
 t.press('Backspace')
 if chat:a.keyboard.insert_text('Signal 580')
 a.wait_for_timeout(850)
 r['writer']=draft_value(a,name)
 b.bring_to_front()
 b.wait_for_timeout(420)
 r['before']=draft_value(b,name)
 note=edit(b,name)
 old=note.input_value()
 write(b,note,marker)
 r['edited']=note.input_value()==marker+old
 if 'save' in cfg[name] and getloc(b,'save',name).is_visible():interact(b,'save',name)
 b.wait_for_timeout(840)
 a.close()
 b.wait_for_timeout(430)
 b.close()
 c=start()
 r['after']=draft_value(c,name)
 log=getloc(c,'log',name).inner_text()
 r['private']=not any(k in log for k in [draft,'Signal 580'])
 r['notes']=edit(c,name).input_value()==marker+old
 target='Signal 580' if chat else ''
 r['setup']=r['initial']==draft and r['writer']==target and r['edited']
 r['shared']=r['peer']==draft
 r['sync']=r['before']==target
 r['stale']=r['after']==draft
 r['exact']=r['after']==target
 r['both']=r['setup'] and r['private'] and r['notes'] and r['exact']
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge',ignore_default_args=['--disable-back-forward-cache'])
  for mode in (sys.argv[3:] or ['clear','replace']):
   for name in sorted(cfg):
    if len(sys.argv)>2 and sys.argv[2] not in name:continue
    path=folder/(name+'.'+mode)
    if path.exists():continue
    f=out/(name+'.html')
    with application(browser,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:test(tab,name,r,mode=='replace')
     except Exception as e:r['issue']=repr(e)[:200]
     path.write_text(json.dumps(r))
     print(n,name,mode,r.get('setup'),r.get('shared'),r.get('both'),r.get('issue'),flush=True)
  browser.close()
