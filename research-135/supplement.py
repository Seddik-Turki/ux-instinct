from exercise import *
def native(tab,name,r):
 p,a=begin(tab,name,r)
 n,m=fields(p,name)
 write(p,n,marker)
 write(p,m,draft)
 c=p.context.new_cdp_session(p)
 for i,(j,cmd,expected) in enumerate([(0,'Undo',[a,draft]),(1,'Undo',[a,'']),(0,'Redo',[marker+a,'']),(1,'Redo',[marker+a,draft])]):
  x=fields(p,name)[j]
  x.click()
  c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=[cmd]))
  c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
  p.wait_for_timeout(320)
  v=r[str(i)]=values(p,name)
  r['step'+str(i)]=v==expected and x.evaluate('e=>document.activeElement===e && document.hasFocus()')
 r['all']=all(r['step'+str(i)] for i in range(4))
 c.detach()
def ime(tab,name,r):
 p,a=begin(tab,name,r)
 c=p.context.new_cdp_session(p)
 for key,t in zip(['notes','message'],fields(p,name)):
  t.click()
  t.press('Control+Home')
  start=t.input_value()
  c.send('Input.imeSetComposition',dict(text='みなと',selectionStart=3,selectionEnd=3))
  p.wait_for_timeout(1200)
  assert t.input_value()=='みなと'+start
  r[key+'Private']=not any('みなと' in v for _,v in saved(p))
  c.send('Input.insertText',dict(text='港'))
  p.wait_for_timeout(1200)
  r[key+'Confirmed']=t.input_value()=='港'+start and any('港' in v for _,v in saved(p))
  t.press('Control+z')
  p.wait_for_timeout(920)
  r[key+'Undo']=t.input_value()==start
 c.detach()
 r['all']=all(r[x+y] for x in ['notes','message'] for y in ['Private','Confirmed','Undo'])
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for name in cfg:
   f=out/(name+'.html')
   matches(f)
   for fn in (native,ime):
    dst=f.with_suffix('.'+fn.__name__)
    if dst.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors)
     try:fn(tab,name,r)
     except Exception as ex:r['issue']=repr(ex)[:170]
     dst.write_text(json.dumps(r))
     print(dst.name,r.get('all'),r.get('issue'),flush=True)
  b.close()


