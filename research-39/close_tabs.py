"""Verify actual overlap using input and persisted-write timestamps from independent tabs."""
from parallel_edits import *
def simultaneous(tab,reverse=False):
 a,b=tab(),tab()
 for p in (a,b):
  p.evaluate("""()=>{
  window.testEvents=[];
  function record(k){testEvents.push([k,performance.timeOrigin+performance.now()])}
  document.addEventListener('input',()=>record('input'),true);
  const store=Storage.prototype.setItem;
  Storage.prototype.setItem=function(k,v){
   const result=store.apply(this,arguments);
   if(this===window.localStorage&&/Amber 236|Basil 574/.test(v))record('saved')
   return result
  }
  }""")
  e=edit(p)
  e.focus()
  e.press('Control+Home' if p==a else 'Control+End')
 # No arbitrary delay between the two insertions.
 for p,t in ([(b,' Basil 574.'),(a,'Amber 236. ')] if reverse else [(a,'Amber 236. '),(b,' Basil 574.')]):p.keyboard.insert_text(t)
 b.wait_for_timeout(2250)
 logs=[p.evaluate('testEvents') for p in (a,b)]
 input_times=[t for events in logs for k,t in events if k=='input']
 save_times=[t for events in logs for k,t in events if k=='saved']
 fresh=value(edit(tab()))
 status=dict(overlap=len(input_times)>=2 and bool(save_times) and max(input_times)<min(save_times),writes=len(save_times),prefix='Amber 236' in fresh,suffix='Basil 574' in fresh,first_local='Amber 236' in value(edit(a)),second_local='Basil 574' in value(edit(b)))
 status['timing']=[[ [k,round(t-min(input_times),1)] for k,t in events] for events in logs] if input_times else []
 status['warning']=any(re.search('conflict|merge|another tab|elsewhere|newer|out of date|overwrit|changed externally',p.locator('body').inner_text(),re.I) for p in [a,b])
 status['conflict_action']=any(p.get_by_role('button',name=re.compile(r'merge|recover|copy|keep both|save as|version|resolve',re.I)).count()>0 for p in [a,b])
 ctx=a.context
 for page in ctx.pages:page.close()
 reopened=tab()
 reopened.wait_for_timeout(450)
 text=value(edit(reopened))
 status['after_close']=[k in text for k in ['Amber 236','Basil 574']]
 status['in_local_storage']=reopened.evaluate('''()=>['Amber 236','Basil 574'].map(t=>Object.values(localStorage).some(s=>s.includes(t)))''')
 return status
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('margin-*-r*-*.html')):
   for reverse in (False,True):
    dest=here/(f.stem+('-reverse' if reverse else '-forward')+'-reopen.json')
    if dest.exists() or not f.with_suffix('.json').exists():continue
    with application(b,f,1280) as (tab,errors):
     try:r=simultaneous(tab,reverse)
     except Exception as e:r={'unclear':str(e)[:120]}
     r['errors']=errors
     print(f.stem,reverse,r.get('overlap'),r.get('after_close'),r.get('in_local_storage'),r.get('unclear',''),flush=True)
     dest.write_text(json.dumps(r,indent=2))
  b.close()

