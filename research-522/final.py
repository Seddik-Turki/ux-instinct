from inspect_stage import *
targets={
'show1-astra-control':('#viewport',118),
'show1-astra-prior':('#stage',122),
'show1-astra-nudge':('#viewport',134),
'show1-sol-control':('.viewport',94),
'show1-sol-prior':('#mq-stage-box',187),
'show1-sol-nudge':('.stage',99),
'show2-astra-control':('#viewer',172),
'show2-astra-prior':('#viewport',132),
'show2-astra-nudge':('#viewport',142),
'show2-sol-control':('.viewport',96),
'show2-sol-prior':('#marquee-model-view',126),
'show2-sol-nudge':('.viewport',97)}
cond='(min-width:640px) and (max-width:760px) and (min-height:350px) and (max-height:425px)'
def repair(name):
 sel,space=targets[name]
 css=f'@media {cond}{{{sel}{{height:calc(100dvh - {space}px)!important;min-height:0!important;max-height:none!important;aspect-ratio:auto!important}}}}'
 js="""(()=>{
 let tab=false
 document.addEventListener('keydown',e=>tab=e.key==='Tab',true)
 document.addEventListener('pointerdown',()=>tab=false,true)
 document.addEventListener('focusin',e=>{
   if(!tab||!e.target.matches('input[type=range]')||!matchMedia('COND').matches)return
   requestAnimationFrame(()=>{
    if(document.activeElement!==e.target)return
    const rect=document.querySelector('SEL').getBoundingClientRect()
    window.scrollBy({top:Math.floor(rect.top)-4,behavior:'instant'})
   })
 },true)
 })()""".replace("SEL",sel).replace("COND",cond)
 extra={
 'show1-astra-control':'#modelCard:not(.expanded){height:calc(100dvh - 8px)!important}',
 'show1-sol-nudge':'.stage-hint{bottom:3px!important;padding-block:3px!important}',
 'show2-astra-nudge':'.view-tools{bottom:5px!important}',
 'show2-sol-control':'.plan{bottom:3px;right:4px;transform:scale(.86);transform-origin:bottom right}.view-hint{bottom:3px}.viewport>canvas{height:calc(100% - 10px)}',
 'show2-sol-nudge':'#mq-v-scene{height:100%!important;min-height:0!important}'
 }.get(name,'')
 if extra:css+=f'@media {cond}{{{extra}}}'
 return css,js
if __name__=='__main__':
 with browser() as b:
  for name,p,d,errors in each(b):
   if Path('final-'+name+'.json').exists():continue
   css,js=repair(name)
   p.add_style_tag(content=css);p.evaluate(js);p.wait_for_timeout(480)
   p.screenshot(path=f'final-{name}-start.jpg',quality=90)
   t=p.locator(targets[name][0]).first
   rows=[];start=angles(p)
   for j in range(32):
    p.keyboard.press('Tab')
    i=sliders(p).evaluate_all('es=>es.indexOf(document.activeElement)')
    if i<0:continue
    p.wait_for_timeout(300)
    p.keyboard.press('ArrowRight');p.wait_for_timeout(340)
    e=sliders(p).nth(i)
    row=dict(index=i,plus=angles(p),stage=t.bounding_box(),slider=e.bounding_box(),hit=e.evaluate("""e=>{let r=e.getBoundingClientRect();return document.activeElement===e&&[.1,.5,.9].every(x=>e.contains(document.elementFromPoint(r.left+x*r.width,r.top+r.height*.5)))}"""))
    row['image']=sha(p.screenshot(path=f'final-{name}-{i}.jpg',quality=90))
    p.keyboard.press('ArrowLeft');p.wait_for_timeout(220);row['back']=angles(p)
    rows.append(row)
    if len(rows)==2:break
   btn=sliders(p).first.bounding_box()
   scroll=p.evaluate('scrollY')
   drag=move(p,btn['x']+.32*btn['width'],btn['y']+.5*btn['height'],.24*btn['width'],False)
   delta=p.evaluate('scrollY')-scroll
   p.set_viewport_size(dict(width=390,height=844));p.wait_for_timeout(500)
   r=dict(source=d['source'],start=start,rows=rows,drag=drag,delta=delta,portrait=angles(p),errors=errors,css=css,js=js)
   Path('final-'+name+'.json').write_text(json.dumps(r))
   print(name,len(rows),[(round(x['stage']['y']),round(x['stage']['height']),round(x['slider']['y']),x['hit']) for x in rows],delta,errors,flush=True)

