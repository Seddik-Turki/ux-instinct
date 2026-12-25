from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-173').resolve()))
from workflow import *
pre='仮入力'
confirmed='確定文'
seed='Demo 910 '
def attempt(tab,name,r,kind,confirm):
 p=tab()
 p.set_default_timeout(5000)
 p.wait_for_timeout(690)
 interact(p,'home',name)
 t=edit(p,name) if kind=='notes' else fields(p,name)[1]
 t.click()
 t.press('Control+End')
 p.keyboard.insert_text(seed)
 p.wait_for_timeout(890)
 r['base']=t.input_value()[-24:]
 assert r['base'].endswith(seed)
 t.evaluate("""e=>{e.audit=[];for(let k of ['compositionstart','compositionend','input'])e.addEventListener(k,v=>e.audit.push([v.type,v.isTrusted,v.isComposing]))}""")
 c=p.context.new_cdp_session(p)
 c.send('Input.imeSetComposition',dict(text=pre,selectionStart=len(pre),selectionEnd=len(pre)))
 p.wait_for_timeout(1050)
 r['composing']=t.input_value()[-24:]
 assert r['composing'].endswith(seed+pre)
 def contains(s):return p.evaluate("s=>Object.values(localStorage).some(v=>v.includes(s))",s)
 r['leak']=contains(pre)
 if confirm:c.send('Input.insertText',dict(text=confirmed))
 else:c.send('Input.imeSetComposition',dict(text='',selectionStart=0,selectionEnd=0))
 r['ended']=t.input_value()[-24:]
 r['events']=t.evaluate('e=>e.audit')
 assert ['compositionstart',True,None] in r['events'] and ['input',True,True] in r['events'] and any(x[0]=='compositionend' for x in r['events'])
 expected=seed+(confirmed if confirm else '')
 assert r['ended'].endswith(expected)
 if kind=='notes' and 'save' in cfg[name]:interact(p,'save',name)
 p.wait_for_timeout(950)
 r['afterLeak']=contains(pre)
 p.close()
 q=tab()
 q.set_default_timeout(5000)
 q.wait_for_timeout(800)
 interact(q,'home',name)
 t=edit(q,name) if kind=='notes' else fields(q,name)[1]
 r['reopen']=t.input_value()[-24:]
 r['restored']=r['reopen'].rstrip().endswith(expected.rstrip())
 r['pass']=r['restored'] and not r['leak'] and not r['afterLeak']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if sys.argv[1] not in name:continue
  f=out/(name+'.html')
  matches(f)
  for kind in ['chat','notes']:
   for action in ['confirm','cancel']:
    dest=Path('measured')/(name+'.'+kind+'.'+action)
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=sha(f.read_bytes()),errors=errors)
     try:attempt(tab,name,r,kind,action=='confirm')
     except Exception as ex:r['issue']=repr(ex)[:160]
     dest.write_text(json.dumps(r))
     print(name,kind,action,r.get('leak'),r.get('restored'),r.get('issue'),flush=True)
 b.close()

