from workflow import *
def pair(tab,name,r,reverse):
 def openapp():
  p=tab()
  p.set_default_timeout(4900)
  p.wait_for_timeout(760)
  interact(p,'home',name)
  return p
 a=openapp()
 b=openapp()
 assert a.context==b.context
 r['steps']=[]
 def capture(p,label):
  t=fields(p,name)[0]
  if not t.is_visible() and 'display' in cfg[name]:
   text=getloc(p,'display',name).inner_text()
  else:text=t.input_value()
  text=' '.join(text.split())
  state='Edited' if text==' '.join((marker+old).split()) else 'Original' if text==' '.join(old.split()) else 'Changed'
  m='Separate tab' if cfg[name].get('separate') and t.is_visible() and label=='Editor' else draft_value(p,name)
  r['steps'].append([label,state,m or 'Empty'])
  return state=='Edited',m==draft
 a.bring_to_front()
 t=edit(a,name)
 old=t.input_value()
 write(a,t,marker)
 capture(a,'Editor')
 b.bring_to_front()
 assert not draft_value(b,name)
 write(b,fields(b,name)[1],draft)
 b.wait_for_timeout(780)
 capture(b,'Chat')
 a.bring_to_front()
 r['held']=capture(a,'Editor')[0]
 if 'save' in cfg[name]:
  if getloc(a,'save',name).is_visible():interact(a,'save',name)
  else:r['saveMissing']=True
 a.wait_for_timeout(700)
 capture(a,'Editor')
 b.bring_to_front()
 capture(b,'Chat')
 for p in ([b,a] if reverse else [a,b]):p.close()
 c=openapp()
 r['edit'],r['draft']=capture(c,'Reopen')
 r['private']=draft not in getloc(c,'log',name).inner_text()
 r['pass']=r['held'] and r['edit'] and r['draft'] and r['private']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  for reverse in [False,True]:
   dest=f.with_suffix('.chatfirst' if reverse else '.editorfirst')
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:pair(tab,name,r,reverse)
    except Exception as e:r['issue']=repr(e)[:180]
    dest.write_text(json.dumps(r))
    print(name,reverse,r.get('pass'),r.get('issue'),flush=True)
 b.close()
