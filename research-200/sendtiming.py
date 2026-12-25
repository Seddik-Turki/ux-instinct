from workflow import *
name='show1-astra-nudge'
f=out/(name+'.html')
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for i in range(4):
  for delay in [0,120]:
   with application(b,f,1280) as (tab,errors):
    p=tab()
    p.wait_for_timeout(790)
    interact(p,'home',name)
    interact(p,'toggle',name)
    write(p,fields(p,name)[1],draft)
    p.evaluate("""()=>{window.stamps=[]; for(const key of ['click','focusin','keydown'])document.addEventListener(key,e=>{if(e.type!=='keydown'||e.key==='N')stamps.push([e.type,e.target.id||e.target.tagName,Math.round(performance.now())])},true)}""")
    getloc(p,'send',name).click()
    if delay:p.wait_for_timeout(delay)
    p.keyboard.type('Next paragraph',delay=32)
    p.wait_for_timeout(300)
    rows.append(dict(source=matches(f)['output'],delay=delay,value=draft_value(p,name),steps=p.evaluate('stamps'),errors=errors))
    Path('sendtiming.json').write_text(json.dumps(rows,indent=2))
    print(delay,rows[-1]['value'],flush=True)
 b.close()
