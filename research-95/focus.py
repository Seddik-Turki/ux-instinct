from commands import *
adapter="""()=>{document.addEventListener('beforeinput',e=>{
 const field=document.activeElement;
 if(!e.isTrusted||!e.cancelable||e.isComposing||!['historyUndo','historyRedo'].includes(e.inputType)||e.target===field||!field.matches('textarea')||!e.target.matches('textarea'))return;
 e.preventDefault();e.stopImmediatePropagation();
 field.dispatchEvent(new InputEvent('beforeinput',{inputType:e.inputType,cancelable:true,bubbles:true}));
},true)}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for stem,t.cfg in read(root/'selectors.json').items():
  f=out/(stem+'.html')
  matches(f)
  with application(b,f,1280) as (tab,errors):
   p=t.start(tab)
   p.evaluate(adapter)
   original=t.note(p).input_value()
   t.prepend(p,'note','Cloud 911 ')
   t.prepend(p,'msg','Mist 327')
   t.note(p).focus()
   observe(p)
   issue(p,'Undo')
   r=dict(errors=errors,local=t.text(p)==[original,'Mist 327'] and t.note(p).evaluate('e=>e===document.activeElement'))
   issue(p,'Redo')
   r['browserRedo']=t.text(p)==['Cloud 911 '+original,'Mist 327']
   if not r['browserRedo']:
    t.note(p).press('Control+Shift+z')
    r['keyboardRedo']=t.text(p)==['Cloud 911 '+original,'Mist 327']
   r['events']=p.evaluate('events95')
   print(stem,r,flush=True)
   f.with_suffix('.focus').write_text(json.dumps(r))
 b.close()
