"""Verify actual overlap using input and persisted-write timestamps from independent tabs."""
from parallel_edits import *
def simultaneous(tab):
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
 a.keyboard.insert_text('Amber 236. ')
 b.keyboard.insert_text(' Basil 574.')
 b.wait_for_timeout(2250)
 logs=[p.evaluate('testEvents') for p in (a,b)]
 input_times=[t for events in logs for k,t in events if k=='input']
 save_times=[t for events in logs for k,t in events if k=='saved']
 fresh=value(edit(tab()))
 status=dict(overlap=len(input_times)>=2 and bool(save_times) and max(input_times)<min(save_times),writes=len(save_times),prefix='Amber 236' in fresh,suffix='Basil 574' in fresh,first_local='Amber 236' in value(edit(a)),second_local='Basil 574' in value(edit(b)))
 status['timing']=[[ [k,round(t-min(input_times),1)] for k,t in events] for events in logs] if input_times else []
 status['warning']=any(re.search('conflict|merge|another tab|elsewhere|newer|out of date|overwrit|changed externally',p.locator('body').inner_text(),re.I) for p in [a,b])
 return status
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('margin-*.html')):
   dest=here/(f.stem+'-simultaneous.json')
   if dest.exists() or not f.with_suffix('.json').exists():continue
   with application(b,f,1280) as (tab,errors):
    try:r=simultaneous(tab)
    except Exception as e:r={'unclear':str(e)[:120]}
    r['errors']=errors
    print(f.stem,r,flush=True)
    dest.write_text(json.dumps(r,indent=2))
  b.close()
