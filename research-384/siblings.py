from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-382').resolve()))
from workflow import *
from concurrent.futures import ThreadPoolExecutor
base=Path('captures')
base.mkdir(exist_ok=True)
one='Inspect the blue arm.'
two='Please measure the mint arm.'
def probe(tab,n,r):
 def open_tab():
  p=tab();p.wait_for_timeout(850)
  return p
 def snap(p,k):
  t=field(p,n,'chat')
  log=loc(p,n,'log').inner_text()
  r[k]=dict(value=value(t),one=log.count(one),two=log.count(two),image=sha(p.screenshot(path=base/(n+'.'+k+'.jpg'),quality=80)))
 def edit(p,s):
  p.bring_to_front()
  t=field(p,n,'chat');t.click();t.press('Control+a');p.keyboard.insert_text(s);p.wait_for_timeout(690)
 a=open_tab();b=open_tab()
 assert not value(field(a,n,'chat')) and not value(field(b,n,'chat'))
 edit(a,one)
 snap(b,'before')
 edit(b,two)
 snap(b,'second')
 a.bring_to_front();a.wait_for_timeout(560)
 snap(a,'first')
 if r['first']['value']==one and r['second']['value']==two:
  t=field(a,n,'chat');t.click()
  if 'send' in cfg[n]:act(a,n,'send')
  else:t.press('Enter')
  a.wait_for_timeout(820)
  snap(a,'sent')
  r['attempt']=True
 else:r['attempt']=False
 b.bring_to_front();b.wait_for_timeout(630)
 snap(b,'other')
 a.close();b.close()
 c=open_tab()
 snap(c,'reopened')
 r['success']=r['attempt'] and r['sent']['one']==1 and all(r[k]['one']==1 and r[k]['two']==0 and r[k]['value']==two for k in ['other','reopened'])
 r['sync']=r['before']['value']==one
def case(n):
 f=out/(n+'.html');dest=base/(n+'.json')
 if dest.exists():return
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:probe(tab,n,r)
   except Exception as ex:r['issue']=repr(ex)[:170]
   print(n,r.get('sync'),r.get('attempt'),r.get('success'),r.get('issue'),flush=True)
   dest.write_text(json.dumps(r,indent=1))
  b.close()
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:list(pool.map(case,[k for k in cfg if not cfg[k].get('fatal')]))
