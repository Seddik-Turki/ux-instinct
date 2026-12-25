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
 b=start()
 a.bring_to_front()
 t=edit(a,name)
 old=t.input_value()
 write(a,t,marker)
 t.press('Control+Home')
 for _ in range(6):a.keyboard.press('Shift+ArrowRight')
 before=marker+old
 after=before.replace('Pollen','Willow',1)
 def snap(key):
  a.wait_for_timeout(360)
  text=t.input_value(timeout=3200)
  obs=t.evaluate("""e=>({focus:e.ownerDocument.activeElement===e,range:e.isContentEditable?e.ownerDocument.getSelection().toString():e.value.slice(e.selectionStart,e.selectionEnd)})""")
  obs['text']='Original' if text==old else 'Pollen' if text==before else 'Willow' if text==after else 'Other'
  obs['prefix']=text[:14]
  r[key]=obs
 snap('selected')
 b.bring_to_front()
 if chat:write(b,fields(b,name)[1],draft)
 b.wait_for_timeout(920)
 r['message']=draft_value(b,name)
 a.bring_to_front()
 snap('returned')
 a.keyboard.insert_text('Willow')
 snap('replaced')
 a.keyboard.press('Control+z')
 snap('undo')
 a.keyboard.press('Control+Shift+z')
 snap('redo')
 if 'save' in cfg[name] and getloc(a,'save',name).is_visible():interact(a,'save',name)
 a.wait_for_timeout(650)
 def seen(p):
  return p.evaluate("""()=>{let found=Object.values(localStorage);return ['Willow 864','Signal 419'].map(phrase=>found.some(v=>v.includes(phrase)))}""")
 r['beforeClose']=seen(a)
 a.close()
 b.wait_for_timeout(450)
 r['afterWriter']=seen(b)
 b.close()
 c=start()
 r['afterPeer']=seen(c)
 r['draft']=draft_value(c,name)
 saved=edit(c,name).input_value()
 r['saved']='Willow' if saved==after else 'Pollen' if saved==before else 'Original' if saved==old else 'Other'
 r['setup']=r['selected']['range']=='Pollen' and r['selected']['text']=='Pollen' and r['message']==(draft if chat else '')
 r['kept']=r['returned']['focus'] and r['returned']['range']=='Pollen'
 r['replace']=r['replaced']['text']=='Willow'
 r['history']=r['replace'] and r['undo']['text']=='Pollen' and r['redo']['text']=='Willow'
 r['both']=r['saved']=='Willow' and r['draft']==r['message']
if __name__=='__main__':
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge',ignore_default_args=['--disable-back-forward-cache'])
  for mode in (sys.argv[3:] or ['chat','idle']):
   for name in sorted(cfg):
    if 'astra-control' not in name:continue
    path=folder/(name+'.probe-'+mode)
    if path.exists():continue
    f=out/(name+'.html')
    with application(browser,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:test(tab,name,r,mode=='chat')
     except Exception as e:r['issue']=repr(e)[:200]
     path.write_text(json.dumps(r))
     print(n,name,mode,r.get('setup'),r.get('history'),r.get('both'),r.get('issue'),flush=True)
  browser.close()
