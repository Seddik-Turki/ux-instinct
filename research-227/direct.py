from views import *
def run_direct(p,f,r,mode):
 name=f.stem
 p.set_default_timeout(5200)
 p.wait_for_timeout(900)
 if mode=='prior':pick(p,name,'urn')
 c=p.locator('canvas:visible').first
 c.scroll_into_view_if_needed()
 p.wait_for_timeout(430)
 point=settings(name).get('point') or locate(p)
 assert point
 r['point']=point
 r['hit']=p.evaluate('([x,y])=>document.elementFromPoint(x,y)?.tagName',point[:2])
 p.mouse.move(*point[:2])
 p.screenshot(path=f.with_suffix('.'+mode+'.jpg'),quality=85)
 r['start']=coords(p,name)
 p.mouse.click(*point[:2])
 r['focus']=p.evaluate('()=>document.activeElement.tagName')
 def snap(k):
  r[k]=coords(p,name)
  im=Image.open(io.BytesIO(c.screenshot())).convert('RGB')
  r[k+'Center']=center(im,name)
  return im
 a=snap('selected')
 p.keyboard.press('ArrowRight')
 b=snap('right')
 p.keyboard.press('ArrowLeft')
 snap('left')
 r['undo']=press(p,name,'Control+z')
 r['redo']=press(p,name,'Control+Shift+z')
 r['stable']=r['start']==r['selected']
 r['moved']=change(r['selected'],r['right'],1)
 r['wrong']=r['selected']!=r['right'] and not r['moved']
 r['diff']=round(max(ImageStat.Stat(ImageChops.difference(a,b)).mean),3) if a.size==b.size else None
 r['pass']=r['stable'] and r['moved'] and r['left']==r['selected']
 r['history']=r['pass'] and r['undo']==r['right'] and r['redo']==r['left']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if len(sys.argv)>1 and sys.argv[1] not in f.stem:continue
  for mode in ['cold','prior']:
   dst=f.with_suffix('.'+mode)
   if dst.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(source=matches(f)['output'],errors=errors)
    try:run_direct(tab(),f,r,mode)
    except Exception as e:r['issue']=repr(e)[:170]
    dst.write_text(json.dumps(r))
    print(f.stem,mode,r.get('pass'),r.get('history'),r.get('issue'),flush=True)
 b.close()
