import sys
from pathlib import Path
lab=Path.cwd()

from workflow import *
modes=['plain','same','changed','pending']
def trial(tab,name,r,mode):
 def openapp():
  p=tab()
  p.set_default_timeout(6800)
  p.wait_for_timeout(840)
  interact(p,'home',name)
  return p
 p=openapp()
 def chat():return fields(p,name)[1]
 def capture(k):
  v=chat().input_value()
  r[k]=[v or 'Empty','Yes' if chat().evaluate('e=>e===document.activeElement') else 'No','Yes' if draft in getloc(p,'log',name).inner_text() else 'No']
  return v
 def key(redo):
  chat().focus()
  p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
  p.wait_for_timeout(420)
 write(p,chat(),draft)
 assert capture('typed')==draft
 if mode=='pending':key(False)
 assert capture('before')==('' if mode=='pending' else draft)
 if mode!='plain':
  t=edit(p,name)
  old=t.input_value()
  if mode in ['pending','changed']:write(p,t,marker)
  else:t.click()
  if 'save' in cfg[name]:interact(p,'save',name)
 p.wait_for_timeout(720)
 capture('after')
 key(mode=='pending')
 capture('one')
 key(mode!='pending')
 capture('two')
 if mode=='pending':key(True)
 capture('final')
 p.close()
 p=openapp()
 capture('reopen')
 r['note']='Untouched'
 if mode!='plain':
  val=edit(p,name).input_value()
  r['note']='Original' if val==old else 'Edited' if val==marker+old else 'Other'
 r['saved']=r['note']==dict(plain='Untouched',same='Original',changed='Edited',pending='Edited')[mode]
 r['kept']=r['before'][0]==r['after'][0]
 r['history']=r['kept'] and [r[k][0] for k in ['one','two','final']]==([draft,'Empty',draft] if mode=='pending' else ['Empty',draft,draft])
 r['private']=all(r[k][2]=='No' for k in ['typed','before','after','one','two','final','reopen'])
 r['draft']=r['reopen'][0]==draft
 r['pass']=all(r[k] for k in ['history','private','saved','draft'])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for mode in modes:
   for name in sorted(cfg):
    if len(sys.argv)>1 and sys.argv[1] not in name:continue
    f=out/(name+'.html')
    dest=lab/(name+'.'+mode)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:trial(tab,name,r,mode)
     except Exception as ex:r['issue']=repr(ex)[:180]
     dest.write_text(json.dumps(r))
     print(name,mode,r.get('history'),r.get('pass'),r.get('issue'),flush=True)
  b.close()
