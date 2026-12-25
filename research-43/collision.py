"""Supplementary same-range edit. Both writers replace the same unique span."""
from liner import *
from playwright.sync_api import sync_playwright
terms=['Interval 314','Reprise 928']
def flags(s):return [term in s for term in terms]
def record(tab,reverse):
 a,b=tab(),tab()
 base=value(edit(a))
 assert value(edit(b))==base
 phrase='the tape hiss'
 pos=base.lower().find(phrase)
 assert pos>=0
 for p in (a,b):
  p.evaluate("""()=>{window.timing=[];function log(k){timing.push([k,performance.timeOrigin+performance.now()])}
  document.addEventListener('input',()=>log('input'),true);
  const write=Storage.prototype.setItem;
  Storage.prototype.setItem=function(k,v){let result=write.apply(this,arguments);if(this===localStorage&&/Interval 314|Reprise 928/.test(v))log('save');return result}}""")
  e=edit(p)
  e.focus()
  e.evaluate('(e,v)=>e.setSelectionRange(...v)',[pos,pos+len(phrase)])
 pair=list(zip((a,b),terms))
 for p,word in pair[::-1] if reverse else pair:p.keyboard.insert_text(word)
 a.wait_for_timeout(2400)
 times=[p.evaluate('timing') for p in (a,b)]
 inputs=[t for events in times for k,t in events if k=='input']
 writes=[t for events in times for k,t in events if k=='save']
 r=dict(overlap=len(inputs)>=2 and bool(writes) and max(inputs)<min(writes),writes=len(writes),attempted=[flags(value(edit(p))) for p in (a,b)])
 for p in (a,b):p.close()
 cold=tab()
 r['storage']=cold.evaluate("Object.entries(localStorage)")
 r['present_in_store']=flags(str(r['storage']))
 r['initial']=flags(value(edit(cold)))
 r['available']=list(r['initial'])
 selector=cold.locator('select:visible').filter(has=cold.locator('option',has_text=re.compile('copy|conflict|recover|revision',re.I))).first
 button=cold.get_by_role('button',name=re.compile('copy|conflict|recover|alternate',re.I)).first
 if selector.count():
  r['control']='select'
  options=selector.locator('option').all()
  choices=[o for o in options if o.get_attribute('value') not in ('',None) and re.search('copy|conflict|recover|revision',o.inner_text(),re.I)]
  if choices:selector.select_option(choices[0].get_attribute('value'))
 elif button.count():
  r['control']='button'
  button.click()
 else:r['control']=None
 cold.wait_for_timeout(1450)
 r['opened']=flags(value(edit(cold)))
 r['available']=[x or y for x,y in zip(r['initial'],r['opened'])]
 r['opening_wrote']=cold.evaluate("v=>JSON.stringify(v)!==JSON.stringify(Object.entries(localStorage))",r['storage'])
 cold.close()
 later=tab()
 r['reopened']=flags(value(edit(later)))
 r['primary_changed']=r['reopened']!=r['initial']
 r['both_survive']=all(r['available']) and not r['primary_changed']
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('liner-*.html')):
   if not f.with_suffix('.json').exists():continue
   for rev in [False,True]:
    dest=root/(f.stem+('-reverse' if rev else '-forward')+'-collision.json')
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     try:r=record(tab,rev)
     except Exception as e:r={'unclear':str(e)[:140] or type(e).__name__}
     r['source']=hashlib.sha256(f.read_bytes()).hexdigest()
     r['errors']=errors
     print(dest.stem,r.get('overlap'),r.get('control'),r.get('available'),r.get('primary_changed'),r.get('unclear'),errors,flush=True)
     dest.write_text(json.dumps(r,indent=2),encoding='utf8')
  b.close()
