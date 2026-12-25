"""Diagnostic only. Two synchronized DOM clicks, separate from real pointer tests."""
from probe import *
msg='Anchor desk 38.'
runs=root/'race';runs.mkdir(exist_ok=True)
def trial(b,n,i):
 path=runs/(n+'.'+str(i)+'.json')
 if path.exists():return
 f=out/(n+'.html')
 with application(b,f,1280) as (tab,errors):
  p=tab();insert(p,n,'chat',msg);p.wait_for_timeout(800);q=tab()
  result={'source':matches(f)['output'],'shared':val(locate(q,n,'chat'))==msg,'errors':errors}
  if result['shared']:
   send=[locate(x,n,'send') for x in (p,q)]
   for t in send:t.wait_for(state='visible')
   deadline=p.evaluate('Date.now()+1100')
   for t in send:
    t.evaluate("""(e,target)=>{window.__race=null;setTimeout(()=>{
     window.__race=[Date.now()-target,e.isConnected,!e.disabled,document.hasFocus()];
     if(e.isConnected&&!e.disabled)e.click();
    },Math.max(0,target-Date.now()))}""",deadline)
   q.wait_for_timeout(2700)
   result['signals']=[t.evaluate('()=>window.__race') for t in send]
   result['visible']=[locate(x,n,'log').inner_text().count(msg) for x in (p,q)]
   r=tab();r.wait_for_timeout(420);result['stored']=locate(r,n,'log').inner_text().count(msg);result['draft']=val(locate(r,n,'chat'))
   result['attempted']=all(s and s[1] and s[2] for s in result['signals'])
   if result['attempted']:result['gap']=abs(result['signals'][0][0]-result['signals'][1][0])
  path.write_text(json.dumps(result))
  print(n,i,result.get('gap'),result.get('visible'),result.get('stored'),errors,flush=True)
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in sys.argv[1:] or cfg:
   for i in range(2):trial(b,n,i)
  b.close()
