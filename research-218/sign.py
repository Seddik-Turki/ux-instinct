from test import *
exec(get(root/'ink.py').split('with sync_playwright()')[0])
target=out/'show2-astra-control.html'
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,640,1280]:
  with application(b,target,w) as (tab,errors):
   p=tab()
   p.add_init_script('('+probe+')("black")')
   p.reload()
   p.wait_for_timeout(850)
   for label in ['initial','selected','moved']:
    if label=='selected':pick(p,target.stem,'capsule')
    if label=='moved':
     for i in range(6):p.keyboard.press('ArrowRight')
    p.wait_for_timeout(420)
    counts=p.evaluate("""()=>{
     const [a,b]=['ORBIT HALL','SCIENCE MUSEUM'].map(k=>{let c=masks.get(k);return c.getContext('2d').getImageData(0,0,c.width,c.height).data});
     let m=0,n=0,both=0;
     for(let i=3;i<a.length;i+=4){m+=a[i]>10;n+=b[i]>10;both+=a[i]>10&&b[i]>10}
     return [m,n,both]
    }""")
    assert counts[0] and counts[1] and not errors
    results.append([w,label,counts])
    print(w,label,counts,flush=True)
 b.close()
Path('sign.json').write_text(json.dumps(results))
