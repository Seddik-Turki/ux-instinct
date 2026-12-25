from overlap import *
here=work
files={k:[None,item(k)] for k in cfg if k.endswith(('packaged','pinned'))}
from commands import issue
from history_probe import afterSend,project
from depth import probe
import csv
original=t.elem
def native(tab,r):
 p=t.start(tab)
 a=t.text(p)[0]
 t.prepend(p,'note','Blue ')
 t.prepend(p,'msg','Sage')
 for i,(key,command,values) in enumerate([('note','Undo',[a,'Sage']),('msg','Undo',[a,'']),('note','Redo',['Blue '+a,'']),('msg','Redo',['Blue '+a,'Sage'])]):
  x=t.elem(p,key)
  x.click()
  issue(p,command)
  r['step'+str(i)]=t.text(p)==values and x.evaluate("e=>document.activeElement===e && document.hasFocus()")
  r['values'+str(i)]=t.text(p)
 r['roundtrip']=all(r['step'+str(i)] for i in range(4))
 t.go(p,1)
 other=t.text(p)
 t.note(p).focus()
 issue(p,'Undo')
 t.msg(p).focus()
 issue(p,'Redo')
 r['room']=t.text(p)==other
 t.go(p,0)
 r['source']=t.text(p)==['Blue '+a,'Sage']
def ime(tab,r):
 p=t.start(tab)
 client=p.context.new_cdp_session(p)
 for k in ['note','msg']:
  x=t.elem(p,k)
  x.focus()
  x.press('Control+Home')
  a=x.input_value()
  client.send('Input.imeSetComposition',dict(text='みなと',selectionStart=3,selectionEnd=3))
  t.wait(p,1200)
  assert x.input_value()=='みなと'+a
  r[k+'Private']=not any('みなと' in v for _,v in t.saved(p))
  client.send('Input.insertText',dict(text='港'))
  t.wait(p,900)
  r[k+'Commit']=x.input_value()=='港'+a and any('港' in v for _,v in t.saved(p))
  x.press('Control+z')
  t.wait(p,400)
  r[k+'Undo']=x.input_value()==a
def access(tab,r):
 p=t.start(tab)
 n=t.note(p)
 m=t.msg(p)
 r['named']=all(x.evaluate('e=>!!(e.getAttribute("aria-label")||e.labels?.length)') for x in [n,m])
 n.focus()
 for j in range(12):
  p.keyboard.press('Tab')
  if m.evaluate("e=>document.activeElement===e&&document.hasFocus()"):break
 r['tab']=m.evaluate("e=>document.activeElement===e&&document.hasFocus()")
 if r['tab']:
  for _ in range(j+1):p.keyboard.press('Shift+Tab')
  r['back']=n.evaluate("e=>document.activeElement===e&&document.hasFocus()")
 r['overflow']=p.evaluate('document.documentElement.scrollWidth>innerWidth')
 r['frameFits']=all(x.evaluate('e=>e.offsetHeight<=innerHeight && e.offsetWidth<=innerWidth') for x in [n,m])
def sent(tab,r):
 p=t.start(tab)
 t.prepend(p,'note','Sea ')
 t.prepend(p,'msg','Lake')
 t.elem(p,'send').click()
 t.wait(p,550)
 t.msg(p).focus()
 issue(p,'Undo')
 r['empty']=t.msg(p).input_value()==''
 t.msg(p).focus()
 issue(p,'Redo')
 r['clear']=t.msg(p).input_value()=='' and t.elem(p,'log').inner_text().count('Lake')==1
 r['notes']=t.note(p).input_value().startswith('Sea ')
def fast(tab,r):
 p=t.start(tab)
 m=t.msg(p)
 m.focus()
 for i in range(3):
  x='Swift'+str(i)
  t.msg(p).focus()
  p.keyboard.insert_text(x)
  t.elem(p,'send').click()
  t.wait(p,400)
  r[x]=t.elem(p,'log').inner_text().count(x)==1 and not t.msg(p).input_value()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for name,pair in files.items():
   if sys.argv[1] not in name:continue
   t.cfg=cfg[name]
   for index in [1]:
    f=pair[index]
    t.elem=elem if index else original
    if index:assert sha(f.read_bytes())==read(f.with_suffix('.json'))['output']
    for sub in sys.argv[2:]:
     dest=here/'outputs'/(f.stem+'.'+sub)
     if dest.exists():continue
     w=390 if sub=='phone' else 1280
     with application(b,f,w) as (tab,errors):
      r=dict(errors=errors)
      try:
       if sub in ('branch','selection','typing','empty'):probe(tab,r,sub)
       else:dict(native=native,ime=ime,access=access,phone=access,offline=t.offline,keyboard=t.undo,sent=sent,fast=fast,afterSend=afterSend,project=project)[sub](tab,r)
      except Exception as e:r['issue']=repr(e)[:145]
      dest.write_text(json.dumps(r))
      print(f.stem,sub,{k:v for k,v in r.items() if type(v)==bool or k in ['errors','issue']},flush=True)
  b.close()

