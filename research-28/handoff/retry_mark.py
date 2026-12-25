from lab import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-gpu'])
 res={}
 for w in (390,1280):
  with load(b,out/'museum-astra-skill-retry.html',w,touch=True) as (p,f,errors):
   c=f.locator('canvas')
   def compare():
    return c.evaluate("""e=>{
    const g=e.getContext('2d'),d=g.getImageData(0,0,e.width,e.height).data;
    if(!e.baseline){e.baseline=d;return}
    let changed=0,x0=e.width,y0=e.height,x1=0,y1=0;
    for(let i=0;i<d.length;i+=4){
     if(Math.max(...[0,1,2].map(j=>Math.abs(d[i+j]-e.baseline[i+j])))<=16)continue;
     changed++;let x=i/4%e.width,y=Math.floor(i/4/e.width);x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x);y1=Math.max(y1,y)
    }
    return {changed,box:changed?[x0,y0,x1,y1]:null}}""")
   compare()
   row=res[w]={}
   for i in [2,3,1]:
    btn=f.locator('.name').nth(i)
    if w==390:btn.tap()
    else:btn.press('Enter')
    p.wait_for_timeout(200)
    row[i]=compare()
    row[i]['focus']=btn.evaluate('e=>e===document.activeElement')
    if w==390:c.screenshot(path=root/f'mark-{i}.png')
   assert not errors
   print(w,row)
 (root/'mark.json').write_text(json.dumps(res,indent=2))
 b.close()
