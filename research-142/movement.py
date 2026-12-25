from workflow import *
def arrows(tab,name,r):
 p=tab()
 p.wait_for_timeout(540)
 interact(p,'home',name)
 y=getloc(p,'yield',name)
 m=fields(p,name)[1]
 write(p,m,draft)
 m.press('ArrowLeft')
 r['caret']=m.evaluate('e=>e.selectionStart')==len(draft)-1
 if 'edit' in cfg[name] and not cfg[name].get('directQty'):interact(p,'edit',name)
 kind=r['kind']=y.evaluate('e=>e.getAttribute("role")||e.type||e.tagName')
 if kind not in ('number','range','spinbutton','slider','text'):return
 def snapshot():
  return [y.evaluate('e=>Number(e.value??e.getAttribute("aria-valuenow"))'),getloc(p,'ingredients',name).inner_text(),draft_value(p,name)]
 y.focus()
 before=snapshot()
 for key in ['ArrowUp','ArrowDown']:
  p.keyboard.press(key)
  p.wait_for_timeout(850)
  cur=snapshot()
  r[key]=cur
  if 'save' in cfg[name] and not cfg[name].get('directQty'):
   r[key+'Focused']=y.evaluate('e=>e===document.activeElement')
   commit(p,name)
   cur[1]=getloc(p,'ingredients',name).inner_text()
   cur[2]=draft_value(p,name)
   if 'edit' in cfg[name]:interact(p,'edit',name)
   y.focus()
  if 'save' not in cfg[name] or cfg[name].get('directQty'):r[key+'Focused']=y.evaluate('e=>e===document.activeElement')
  if key=='ArrowUp':r['scaled']=cur[0]>before[0] and cur[1]!=before[1] and cur[2]==draft
  else:r['restored']=cur==before
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in cfg:
  if cfg[name].get('startupError'):continue
  if len(sys.argv)>1 and sys.argv[1] not in name:continue
  f=out/(name+'.html')
  dest=f.with_suffix('.movement')
  if dest.exists():continue
  matches(f)
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:arrows(tab,name,r)
   except Exception as e:r['issue']=repr(e)[:130]
   dest.write_text(json.dumps(r))
   print(name,{k:v for k,v in r.items() if not isinstance(v,list)},flush=True)
 b.close()





