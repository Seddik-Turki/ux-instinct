import sys
from pathlib import Path
here=Path(__file__).resolve().parent
src=here
sys.path.append(str(src))
from workflow import *
first='Amber 715'
second='Violet 826'
modes=['chatkeys','prosekeys','chatbrowser','prosebrowser']
def run(tab,name,r,mode):
 chat=mode.startswith('chat')
 def start():
  p=tab()
  p.set_default_timeout(4600)
  p.wait_for_timeout(670)
  interact(p,'home',name)
  return p
 def field():return fields(p,name)[int(chat)] if chat else edit(p,name)
 def val():return fields(p,name)[int(chat)].input_value()
 def switch(dest):
  if not chat and 'save' in cfg[name]:getloc(p,'save',name).click()
  getloc(p,dest,name).click()
  if dest=='other':r['switchMs']=round((time.monotonic()-clock)*1000)
  p.wait_for_timeout(510)
  for sel in cfg[name].get('drawers',[]):
   if p.locator(sel).get_attribute('aria-expanded')=='false':
    p.locator(sel).click()
    p.wait_for_timeout(320)
 def enter(token):
  t=field()
  base=t.input_value()
  assert (base=='' if chat else bool(base.strip())),repr(base[:40])
  r.setdefault('baseline',[]).append(sha(base.encode()))
  t.click()
  t.press('Control+Home')
  p.keyboard.insert_text(token)
  return base
 def snap(label,base):
  v=val()
  r['steps'].append([label,'Original' if v==base else first if v==first+base else second if v==second+base else (v[:36] or 'Empty') if chat else 'Changed', 'Yes' if fields(p,name)[int(chat)].evaluate('e=>document.activeElement===e && document.hasFocus()') else 'No'])
  return v
 p=start()
 r['steps']=[]
 import time
 a=enter(first)
 clock=time.monotonic()
 switch('other')
 b=enter(second)
 p.wait_for_timeout(290)
 values=[snap('Second',b)]
 c=p.context.new_cdp_session(p)
 for redo in [False,False,True,True]:
  if mode.endswith('keys'):p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
  else:
   c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Redo' if redo else 'Undo']))
   c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
  p.wait_for_timeout(280)
  values.append(snap('Second',b))
 r['history']=values==[second+b,b,b,second+b,second+b]
 r['focus']=all(t[2]=='Yes' for t in r['steps'])
 switch('home')
 field()
 r['return']=snap('First',a)==first+a
 p.close()
 p=start()
 field()
 r['first']=snap('First',a)==first+a
 def private():return all(word not in getloc(p,'log',name).inner_text() for word in [first,second])
 r['private']=private()
 if not chat and 'save' in cfg[name]:
  p.close()
  p=start()
 interact(p,'other',name)
 field()
 r['second']=snap('Second',b)==second+b
 r['private']=r['private'] and private()
 r['pass']=all(r[k] for k in ['first','second','return','private','history','focus'])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for rep in ['one','two']:
   for name in sorted(cfg):
    if sys.argv[1] not in name:continue
    f=out/(name+'.html')
    meta=matches(f)
    for mode in modes:
     path=here/(name+'.'+rep+'.'+mode)
     if path.exists():continue
     with application(b,f,1280) as (tab,errors):
      r=dict(source=meta['output'],errors=errors)
      try:run(tab,name,r,mode)
      except Exception as e:r['issue']=repr(e)[:195]
      path.write_text(json.dumps(r))
      print(name,mode,r.get('pass'),r.get('issue'),flush=True)
  b.close()
