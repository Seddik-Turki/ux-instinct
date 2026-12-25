from stagecheck import *
with browser() as b:
 for n,_,_,_,f,r in jobs():
  if n!=515:continue
  dest=stage/(f.stem+'-editor.json')
  if dest.exists():continue
  result=dict(source=r['output'])
  with application(b,f,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(1150);p.set_default_timeout(2300)
   result['errors']=errors
   try:
    choices=[]
    for frame in p.frames:
     if frame!=p.main_frame and not frame.frame_element().is_visible():continue
     for t in frame.locator('textarea:visible,[contenteditable=true]:visible').all():
      if not t.is_editable():continue
      val=lambda t=t:t.evaluate("e=>'value' in e?e.value:e.innerText")
      if len(val())>8:choices.append((t,val))
    result['available']=len(choices)
    t,val=choices[0]
    result['field']=t.evaluate("e=>[e.id,e.getAttribute('aria-label'),document.title]")
    old=val();pose=angles(p);t.click();p.keyboard.press('Control+Home');p.keyboard.insert_text('Scene cue 82 ');p.wait_for_timeout(450)
    result['edit']=val()!=old and 'Scene cue 82' in val()
    p.keyboard.press('Control+z');p.wait_for_timeout(440)
    result['undo']=old==val() and pose==angles(p)
   except Exception as e:result['issue']=type(e).__name__+' '+str(e)[:100]
  dest.write_text(json.dumps(result));print(f.stem,result.get('edit'),result.get('undo'),result.get('issue'),flush=True)
