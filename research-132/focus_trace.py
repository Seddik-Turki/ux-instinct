from exercise import *
def trial(tab,name,mode):
 p,a=begin(tab,name,{})
 n,m=fields(p,name)
 for k,t in zip(['notes','chat'],[n,m]):
  t.evaluate("""(t,k)=>{t.events=[];for(const typ of ['focus','blur','input','beforeinput']) t.addEventListener(typ,e=>{const row={type:e.type,input:e.inputType,active:document.activeElement===e.target,prevented:e.defaultPrevented};t.events.push(row);queueMicrotask(()=>row.prevented=e.defaultPrevented)},true)}""",k)
 write(p,n,marker)
 write(p,m,draft)
 n.click()
 assert values(p,name)==[marker+a,draft]
 for t in [n,m]:t.evaluate('t=>t.events=[]')
 if mode=='shortcut':p.keyboard.press('Control+z')
 else:
  c=p.context.new_cdp_session(p)
  c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=['Undo']))
  c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
  c.detach()
 p.wait_for_timeout(620)
 return dict(notes=n.evaluate('e=>e.events'),chat=m.evaluate('e=>e.events'),notesFocused=n.evaluate('e=>e===document.activeElement && document.hasFocus()'),undidNotes=values(p,name)[0]==a,draftPreserved=values(p,name)[1]==draft)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in ['show1-sol-nudge','show1-astra-nudge']:
  results=[]
  for i in range(2):
   for mode in ['shortcut','browser']:
    f=out/(name+'.html')
    matches(f)
    with application(b,f,1280) as (tab,errors):
     r=trial(tab,name,mode)
     results.append(dict(run=i,mode=mode,errors=errors,**r))
  f.with_suffix('.focus').write_text(json.dumps(results,indent=2))
  print(name,[(r['mode'],r['undidNotes'],r['draftPreserved']) for r in results],flush=True)
 b.close()
