from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-382').resolve()))
from workflow import *
from concurrent.futures import ThreadPoolExecutor
shots=Path('captures')
shots.mkdir(exist_ok=True)
first='Check the blue arm.'
later='Can we shorten the red arm?'
tag='Kinetic 853 '
def probe(tab,n,r,mode,base):
 def open_tab():
  p=tab();p.wait_for_timeout(750);p.set_default_timeout(5000)
  return p
 def snap(p,label):
  t=field(p,n,'chat')
  d=dict(chat=value(t),count=loc(p,n,'log').inner_text().count(first))
  d['image']=sha(p.screenshot(path=shots/(base+'.'+label+'.jpg'),quality=78))
  d['note']=value(field(p,n,'note'))
  r[label]=d
  return d
 a=open_tab()
 initial=value(field(a,n,'note'))
 write(a,field(a,n,'note'),tag)
 write(a,field(a,n,'chat'),first)
 a.wait_for_timeout(650)
 assert snap(a,'origin')['chat']==first
 b=open_tab()
 b0=snap(b,'peer')
 if b0['chat']!=first:
  r['outcome']='Not shared'
  return
 expected=later if mode=='competing' else ''
 if mode=='competing':
  a.bring_to_front()
  t=field(a,n,'chat');t.click();t.press('Control+a')
  a.keyboard.insert_text(later)
  a.wait_for_timeout(840)
  assert snap(a,'newer')['chat']==later
 b.bring_to_front()
 check=snap(b,'before')
 if check['chat']!=first:
  r['outcome']='Peer changed before send'
  return
 t=field(b,n,'chat')
 t.click()
 if 'send' in cfg[n]:act(b,n,'send')
 else:b.keyboard.press('Enter')
 b.wait_for_timeout(790)
 posted=snap(b,'sent')
 a.bring_to_front();a.wait_for_timeout(700)
 home=snap(a,'home')
 r['posted']=posted['count']==1
 r['shared']=home['count']==1
 r['kept']=home['chat']==expected
 if not r['posted']:r['outcome']='Peer did not send';return
 for k,key in [('undo','Control+z'),('redo','Control+Shift+z')]:
  t=field(a,n,'chat');t.click();t.press(key);a.wait_for_timeout(480)
  snap(a,k)
 r['resurrected']=any(first in r[k]['chat'] for k in ['home','undo','redo'])
 r['notes']=all(r[k]['note']==tag+initial for k in ['home','undo','redo'])
 a.close();b.close()
 c=open_tab()
 last=snap(c,'final')
 r['durable']=last['count']==1 and last['note']==tag+initial and last['chat']==expected
 r['ok']=r['shared'] and r['kept'] and not r['resurrected'] and r['notes'] and r['durable'] and r['redo']['chat']==expected
 r['outcome']='Passed' if r['ok'] else 'Review'
def case(args):
 study,n,mode=args
 base=str(study)+'-'+n+'.'+mode
 d=root.parent/('research-'+str(study));f=d/'outputs'/(n+'.html')
 cfg[n]=read(d/'selectors.json')[n]
 path=shots/(base+'.json')
 if path.exists():return
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:probe(tab,n,r,mode,base)
   except Exception as e:r['issue']=repr(e)[:200]
   path.write_text(json.dumps(r,indent=1))
   print(base,r.get('outcome'),r.get('issue'),errors,flush=True)
  b.close()
if __name__=='__main__':
 study=int(sys.argv[1])
 sel=read(root.parent/f'research-{study}'/'selectors.json')
 tasks=[(study,n,a) for n,s in sel.items() if not s.get('fatal') and (n.endswith('-nudge') or study==382) and (len(sys.argv)<3 or sys.argv[2] in n) for a in ['same','competing']]
 with ThreadPoolExecutor(2) as pool:list(pool.map(case,tasks))
