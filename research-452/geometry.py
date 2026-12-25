from measure import *
with browser() as b:
 records={}
 for case in cases:
  with application(b,base/(case+'.html'),1280) as (tab,errors):
   p=tab()
   p.evaluate("""()=>{window.__audit=[]; const c=document.querySelector('#roof').getContext('2d'); for (let k of ['moveTo','lineTo','setTransform','fillRect','arc','bezierCurveTo','quadraticCurveTo']){const old=c[k].bind(c);c[k]=(...args)=>{__audit.push([k,...args]);return old(...args)}}}""")
   for width in widths:
    p.set_viewport_size(dict(width=width,height=860));p.wait_for_timeout(380)
    box=p.locator('#roof').bounding_box()
    for state in states:
     if state=='orbit':gesture(p,[box['x']+box['width']*.12,box['y']+box['height']*.61,round(box['width']*.24),-13])
     if state=='zoom':p.click('#zoomIn')
     p.wait_for_timeout(250)
     p.evaluate("()=>{const el=document.querySelector('#scene');window.__saved=el.style.width;el.style.width=(el.getBoundingClientRect().width-2)+'px'}")
     p.wait_for_timeout(220)
     p.evaluate("()=>{window.__audit=[];document.querySelector('#scene').style.width=window.__saved}")
     p.wait_for_timeout(300)
     ops=p.evaluate("()=>window.__audit")
     assert len(ops)>100,(case,width,state)
     records[case+'.'+str(width)+'.'+state]=sha(json.dumps(ops).encode())
   assert not errors
(base/'geometry.json').write_text(json.dumps(records,indent=2))
print(sum(records['original.'+str(w)+'.'+k]==records['placed.'+str(w)+'.'+k] for w in widths for k in states))

