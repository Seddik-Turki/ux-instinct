from verified import *
def escape(tab,r):
 p=tab()
 click(p,'^Ruby$')
 r['initial']=label(p)
 x,y=frame(p)['Ruby'][:2]
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+60,y+20,steps=6)
 p.wait_for_timeout(150)
 r['dragged']=label(p)
 p.keyboard.press('Escape')
 p.wait_for_timeout(270)
 r['escape']=label(p)
 p.mouse.move(x+85,y+30,steps=5)
 p.mouse.up()
 p.wait_for_timeout(280)
 r['released']=label(p)
 r['cancelled']=r['initial']!=r['dragged'] and r['initial']==r['escape']==r['released']
def undo(tab,r):
 p=tab()
 click(p,'^Ruby$')
 r['initial']=label(p)
 move(p,r)
 p.keyboard.press('Control+z')
 p.wait_for_timeout(300)
 r['undo']=label(p)
 p.keyboard.press('Control+Shift+z')
 p.wait_for_timeout(300)
 r['redo']=label(p)
 r['step']=r['tracked'] and r['initial']==r['undo'] and r['redo']==r['coords']
def run(folder,items):
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for key,m,a in items:
   f=folder/f"{key}-{m.split('-')[-1]}-{a}.html"
   dest=f.with_suffix('.edits')
   if dest.exists():continue
   deadline=time.monotonic()+430
   while not f.with_suffix('.json').exists():
    if time.monotonic()>deadline:raise TimeoutError
    time.sleep(3)
   if not f.exists():continue
   matches(f)
   data={}
   for test in [escape,undo]:
    with application(b,f,1280) as (tab,errors):
     r=data[test.__name__]=dict(errors=errors)
     try:test(tab,r)
     except Exception as exc:r['review']=str(exc)[:180]
   dest.write_text(json.dumps(data,indent=2))
   print(f.stem,data['escape'].get('cancelled'),data['undo'].get('step'),flush=True)
  b.close()
if __name__=='__main__':run(out,plan)
