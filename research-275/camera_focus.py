from test import *
def scenario(p,name,r):
 p.set_default_timeout(6000)
 p.wait_for_timeout(800)
 r['start']=coords(p,name)
 pick(p,name,'planet')
 r['selected']=coords(p,name)
 p.screenshot(path=out/(name+'.cameraselected.jpg'),quality=83)
 r['moved']=press(p,name,'ArrowRight')
 p.screenshot(path=out/(name+'.cameramoved.jpg'),quality=83)
 target=p.get_by_role('button',name=re.compile('^(North|Front)$',re.I)).first
 r['preset']=target.inner_text()
 target.click()
 p.wait_for_timeout(870)
 r['actualFocus']=focus(target)
 if not r['actualFocus']:target.focus()
 assert focus(target)
 r['presetPose']=coords(p,name)
 p.screenshot(path=out/(name+'.camerapresetPose.jpg'),quality=83)
 p.evaluate("""()=>{window.pressEvents=[];addEventListener('keydown',e=>pressEvents.push([e.isTrusted,e.target.tagName,e.key,e.target.innerText.slice(0,32)]),true)}""")
 r['after']=press(p,name,'ArrowRight')
 p.screenshot(path=out/(name+'.cameraafter.jpg'),quality=83)
 r['events']=p.evaluate('pressEvents')
 assert r['events'][0][:3]==[True,'BUTTON','ArrowRight']
 r['movedFirst']=change(r['start'],r['moved'],1)
 r['changed']=r['after']!=r['presetPose']
 r['undo']=press(p,name,'Control+z')
 r['redo']=press(p,name,'Control+Shift+z')
 r['history']=r['movedFirst'] and not r['changed'] and r['presetPose']==r['moved']==r['redo'] and r['undo']==r['start']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  dest=f.with_suffix('.camera')
  if dest.exists() or not f.with_suffix('.narrow').exists():continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   scenario(tab(),f.stem,r)
   assert not errors
   dest.write_text(json.dumps(r))
   print(f.stem,r['actualFocus'],r['changed'],r['history'],flush=True)
 b.close()
