from transfer import *
name='show1-astra-nudge'
f=out/(name+'.html')
source=matches(f)['output']
records=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for i in range(4):
  for delay in [0,120]:
   with application(b,f,1280) as (tab,errors):
    p=tab()
    p.set_default_timeout(5500)
    p.wait_for_timeout(800)
    interact(p,'home',name)
    interact(p,'toggle',name)
    write(p,fields(p,name)[1],draft)
    p.evaluate("""()=>{window.trail=[];
     document.addEventListener('click',e=>{if(e.target.closest('.send'))trail.push(['click',performance.now()])},true)
     const w=document.querySelector('iframe.chatfield').contentWindow;
     w.addEventListener('message',e=>{if(e.data?.send)trail.push(['receive',performance.now(),w.document.querySelector('textarea')?.value.length])},true)
     w.document.addEventListener('input',e=>trail.push(['input',performance.now(),e.target.value.length]),true)
    }""")
    getloc(p,'send',name).click()
    if delay:p.wait_for_timeout(delay)
    p.keyboard.insert_text(first)
    p.wait_for_timeout(770)
    m=draft_value(p,name)
    copies=getloc(p,'log',name).inner_text().count(draft)
    r=dict(delay=delay,source=source,trail=p.evaluate('trail'),draft=m,copies=copies,errors=errors,passed=m==first and copies==1)
    records.append(r)
    Path('sendorder.json').write_text(json.dumps(records,indent=2))
    print(delay,m,copies,flush=True)
 b.close()
