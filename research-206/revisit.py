import sys
from pathlib import Path
base=Path(__file__).resolve().parent
old='historical' in sys.argv
if old:sys.path.insert(0,str(base.parent/'research-195'))
from transfer import *
def examine(tab,name,r,mode):
 chat=mode.startswith('chat')
 p=tab()
 p.set_default_timeout(5100)
 p.wait_for_timeout(790)
 def select(key,save=False):
  if save and not chat and 'save' in cfg[name]:
   if not (name in ['show1-astra-control','show2-astra-control'] and getloc(p,'save',name).is_disabled()):interact(p,'save',name)
  interact(p,key,name)
  t=fields(p,name)[1] if chat else edit(p,name)
  t.click()
  return t
 def insert(key,value):
  t=select(key,key=='other')
  before=t.input_value()
  assert not before if chat else before.strip()
  t.press('Control+Home')
  p.keyboard.insert_text(value)
  p.wait_for_timeout(380)
  assert t.input_value()==value+before
  return before
 a=insert('home',first)
 b=insert('other',second)
 c=p.context.new_cdp_session(p)
 r['steps']=[]
 r['wrong']=False
 r['focus']=True
 def sample(key):
  t=fields(p,name)[int(chat)]
  v=t.input_value()
  own,foreign,baseline=(first,second,a) if key=='home' else (second,first,b)
  r['wrong']|=foreign in v or (not chat and (b if key=='home' else a)==v)
  focused=t.evaluate("e=>document.activeElement===e && document.hasFocus()")
  r['focus']&=focused
  label='Original' if v==baseline else own if v==own+baseline else 'Other show' if foreign in v else 'Changed'
  r.setdefault('values',[]).append(sha(v.encode()))
  r['steps'].append(['First' if key=='home' else 'Second',label,'Yes' if focused else 'No'])
  return v
 for key,original,marker in [('home',a,first),('other',b,second)]:
  select(key,True)
  values=[sample(key)]
  for redo in [False,True]:
   if mode.endswith('keys'):p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
   else:
    c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Redo' if redo else 'Undo']))
    c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
   p.wait_for_timeout(340)
   values.append(sample(key))
  r[key]=values==[marker+original,original,marker+original]
 for key,original,marker in [('home',a,first),('other',b,second)]:
  select(key,True)
  r[key+'Final']=sample(key)==marker+original
 r['both']=r['homeFinal'] and r['otherFinal']
 r['pass']=r['home'] and r['other'] and r['both'] and r['focus'] and not r['wrong']
if __name__=='__main__':
 folder=base/('historical' if old else 'revisit')
 folder.mkdir(exist_ok=True)
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for name in sorted(cfg):
   if sys.argv[1] not in name:continue
   f=out/(name+'.html')
   for mode in modes:
    dst=folder/(name+'.'+mode)
    if dst.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(source=matches(f)['output'],errors=errors)
     try:examine(tab,name,r,mode)
     except Exception as e:r['issue']=repr(e)[:185]
     dst.write_text(json.dumps(r))
     print(name,mode,r.get('pass'),r.get('issue'),flush=True)
  b.close()
