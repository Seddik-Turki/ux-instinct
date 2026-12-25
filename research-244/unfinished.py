from workflow import *
def trial(tab,name,r):
 prompts=r['prompts']=[]
 def openapp():
  p=tab()
  p.set_default_timeout(4900)
  def dismiss(dialog):
   prompts.append(dialog.type)
   dialog.dismiss()
  p.on('dialog',dismiss)
  p.wait_for_timeout(780)
  interact(p,'home',name)
  return p
 p=openapp()
 def active():
  t=fields(p,name)[0]
  return t if t.is_visible() and t.is_editable() else edit(p,name)
 def sample(label):
  t=active()
  n=t.input_value()
  m=draft_value(p,name)
  status='Edited' if n==marker+old else 'Original' if n==old else 'Leaked' if marker in n else 'Different'
  r['steps'].append([label,status,m or 'Empty'])
  return status,m
 r['steps']=[]
 write(p,fields(p,name)[1],draft)
 t=active()
 old=t.input_value()
 write(p,t,marker)
 assert sample('Tidelands')==('Edited',draft)
 if t.is_visible() and (t.evaluate("e=>!!e.closest('dialog:modal,[role=dialog][aria-modal=true]')") or (cfg[name]['note'].startswith('frame:') and p.locator('dialog:modal iframe:visible,[role=dialog][aria-modal=true] iframe:visible').count()>0)):
  r['guard']=True
  r['blockedByEditor']=True
  r['steps']+=[['Modal','Close or save','—']]*3
  return
 interact(p,'other',name)
 notices=p.locator('[role=status]:visible').all_inner_texts()
 if any('before switching' in v.lower() for v in notices):
  r['notices']=notices
  r['guard']=True
  r['stillHome']=getloc(p,'home',name).get_attribute('aria-current')=='true'
  assert r['stillHome'] and sample('Blocked')==('Edited',draft)
  r['steps']+=[['Prompt','Save or cancel','—']]*2
  return
 if prompts or p.locator('dialog[open], [role=alertdialog]:visible').count():
  r['guard']=True
  r['steps']+=[['Prompt','Check manually','—']]*3
  return
 other=sample('Glasshouse')
 r['isolated']=other==('Different','')
 interact(p,'home',name)
 back=sample('Tidelands')
 r['edit']=back[0]=='Edited'
 r['chat']=back[1]==draft
 p.close()
 p=openapp()
 again=sample('Reopen')
 r['recovered']=again==('Edited',draft)
 r['both']=r['isolated'] and r['chat'] and r['edit']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if len(sys.argv)>1 and sys.argv[1]!=name:continue
  f=out/(name+'.html')
  dest=f.with_suffix('.unfinished')
  if dest.exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:trial(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:180]
   dest.write_text(json.dumps(r))
   print(name,r.get('steps'),r.get('issue'),flush=True)
 b.close()
