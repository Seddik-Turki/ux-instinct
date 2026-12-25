from exercise import *
def test_resume(p,name,r):
 p.wait_for_timeout(820)
 x,y=read(out/(name+'.narrow'))['point'][:2]
 r['start']=coords(p,name)
 p.mouse.click(x,y)
 r['first']=press(p,name,'ArrowRight')
 r['back']=press(p,name,'Control+z')
 r['valid']=change(r['start'],r['first'],1) and r['start']==r['back']
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+45,y+21,steps=11)
 r['preview']=coords(p,name)
 p.set_viewport_size(dict(width=1040,height=860))
 p.wait_for_timeout(540)
 r['resize']=coords(p,name)
 p.mouse.move(x+47,y+21)
 p.mouse.up()
 r['release']=coords(p,name)
 r['redo']=press(p,name,'Control+Shift+z')
 r['cancel']=r['release']==r['start'] and change(r['start'],r['preview'],1)
 r['keptRedo']=r['valid'] and r['cancel'] and r['redo']==r['first']
 r['point']=locate(p)
 x,y=r['point'][:2]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x-33,y+12,steps=10)
 p.mouse.up()
 r['again']=coords(p,name)
 r['undo']=press(p,name,'Control+z')
 r['replay']=press(p,name,'Control+Shift+z')
 r['fresh']=change(r['redo'],r['again'],1) and r['undo']==r['redo'] and r['replay']==r['again']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('show*.html')):
  path=f.with_suffix('.resume')
  if path.exists() or not f.with_suffix('.narrow').exists():continue
  if not read(f.with_suffix('.canvas')).get('pass'):continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:test_resume(tab(),f.stem,r)
   except Exception as e:r['issue']=repr(e)[:210]
   path.write_text(json.dumps(r))
   print(f.stem,r.get('valid'),r.get('cancel'),r.get('keptRedo'),r.get('fresh'),r.get('issue'),flush=True)
 b.close()
