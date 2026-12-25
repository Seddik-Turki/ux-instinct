from workflow import *
f=out/'show2-sol-control.html'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 results=[]
 for w in [320,390,440,441,460]:
  with application(b,f,w) as (tab,errors):
   p=tab()
   p.wait_for_timeout(660)
   r=p.evaluate("""()=>{
    const size=()=>document.documentElement.scrollWidth
    const before=size(), tests={}
    for(const selector of ['label.sr-only','p.sr-only','caption.sr-only','td .sr-only','.schedule-scroller','.timeline']){
     const style=document.createElement('style')
     style.textContent=selector+(selector.startsWith('.')?'{position:relative}':'{left:0;top:0}')
     document.head.appendChild(style)
     tests[selector]=size();style.remove()
    }
    return {before,tests,after:size()}
   }""")
   results.append(dict(source=matches(f)['output'],width=w,errors=errors,**r))
   print(w,r,flush=True)
 b.close()
Path('narrow.json').write_text(json.dumps(results))
