from exercise import *
next_text='Iris 174'
def check(tab,name,mode,r):
 p,a=begin(tab,name,r)
 n,m=fields(p,name)
 write(p,n,marker)
 write(p,m,draft)
 r['typed']=values(p,name)==[marker+a,draft]
 interact(p,'send',name)
 p.wait_for_timeout(1060)
 r['sent']=values(p,name)
 r['visible']=getloc(p,'log',name).inner_text().count(draft)
 write(p,m,next_text)
 r['new']=values(p,name)
 def command(t,redo=False):
  t.click()
  if mode=='shortcut':p.keyboard.press('Control+Shift+z' if redo else 'Control+z')
  else:
   c=p.context.new_cdp_session(p)
   c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Redo' if redo else 'Undo']))
   c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
   c.detach()
  p.wait_for_timeout(400)
  return values(p,name)
 r['undo1']=command(m)
 r['undo2']=command(m)
 r['redo']=command(m,True)
 r['undoNote']=command(n)
 r['copies']=getloc(p,'log',name).inner_text().count(draft)
 r['retired']=r['typed'] and r['visible']==r['copies']==1 and r['sent']==r['undo1']==r['undo2']==[marker+a,'']
 r['newDraft']=r['new']==r['redo']==[marker+a,next_text]
 r['independent']=r['undoNote']==[a,next_text]
 r['pass']=r['retired'] and r['newDraft'] and r['independent']
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for name in cfg:
   if cfg[name].get('modal') or cfg[name].get('startupError') or len(sys.argv)>1 and sys.argv[1] not in name:continue
   f=out/(name+'.html')
   matches(f)
   for mode in ['shortcut','browser']:
    dst=f.with_suffix('.sent'+mode)
    if dst.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors)
     try:check(tab,name,mode,r)
     except Exception as e:r['issue']=repr(e)[:240]
     dst.write_text(json.dumps(r))
     print(name,mode,r.get('retired'),r.get('newDraft'),r.get('independent'),r.get('issue'),flush=True)
  b.close()
