from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-200'))
from workflow import *
name='show1-astra-nudge'
src=out/(name+'.html')
orig=get(src)
meta=matches(src)
patch=orig.replace('  state.sending=true;',"""  state.selectedDrafts[room]=null;
  messageInput.value='';
  messageInput.focus({preventScroll:true});
  state.sending=true;""").replace('if(!composingNow()&&window.matchMedia("(min-width:651px)").matches)messageInput.focus();','').replace('if(room===state.room)notice("The message is still in your draft.', 'if(room===state.room&&!messageInput.value){state.selectedDrafts[room]=captured.id;showDraft();}\n    if(room===state.room)notice("The message is still in your draft.')
assert patch.count('state.selectedDrafts[room]=captured.id;showDraft();')==1
f=lab/'diagnostic.html'
f.write_bytes(patch.encode())
f.with_suffix('.json').write_text(json.dumps(dict(source=meta['output'],output=sha(f.read_bytes()))))
def trial(tab,r,mode):
 p=tab()
 p.wait_for_timeout(760)
 interact(p,'home',name)
 if mode=='move':edit(p,name)
 write(p,fields(p,name)[1],draft)
 p.evaluate("""fail=>{
  const original=navigator.locks.request.bind(navigator.locks);
  window.inFlight=false;
  navigator.locks.request=async (name,...args)=>{
    if(!name.includes('send.'))return original(name,...args)
    window.inFlight=true;
    await new Promise(resolve=>window.finish=resolve);
    window.inFlight=false;
    if(fail)throw Error('Synthetic send failure')
    return original(name,...args)
  }
 }""",mode.startswith('fail'))
 getloc(p,'send',name).click()
 assert p.evaluate('window.inFlight')
 if mode=='move':fields(p,name)[0].click()
 if mode in ['type','failtype']:p.keyboard.type('Next paragraph',delay=25)
 r['pending']=draft_value(p,name)
 p.evaluate('finish()')
 p.wait_for_timeout(850)
 r['after']=draft_value(p,name)
 r['posted']=getloc(p,'log',name).inner_text().count(draft)
 r['focus']=p.evaluate('document.activeElement.id')
 r['pass']=r['posted']==int(not mode.startswith('fail')) and (r['focus']=='descriptionInput' if mode=='move' else r['after']==(draft if mode=='fail' else 'Next paragraph'))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for i in range(2):
  for mode in ['type','move','fail','failtype']:
   for file in [src,f]:
    dest=lab/f'{i}-{mode}-{file.stem}.json'
    if dest.exists():continue
    with application(b,file,1280) as (tab,errors):
     r=dict(errors=errors,mode=mode,patch=file==f)
     try:trial(tab,r,mode)
     except Exception as e:r['issue']=repr(e)[:160]
     dest.write_text(json.dumps(r))
     print(mode,file==f,r.get('pass'),r.get('issue'),flush=True)
 b.close()
