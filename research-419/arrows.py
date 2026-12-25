from probe import *
strokes=['start','pick','tap','hold','undo','undoAgain','redo']
def test(b,n):
 f=out/(n+'.html')
 path=dest/(n+'.arrows.json')
 if path.exists():return
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(680)
  r=dict(app=n,source=matches(f)['output'],errors=errors)
  if cfg[n].get('noChat'):insert(p,n,'label','Quiet 72.')
  else:insert(p,n,'chat','Quiet 72.')
  ready(p)
  def snap(k):
   p.wait_for_timeout(310)
   r[k]=dict(angles=angles(p,n),values=readall(p,n),focus=p.evaluate("document.activeElement.id||document.activeElement.tagName"),sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=78)))
  snap('start')
  p.mouse.click(*grips[n]['left'][:2]);snap('pick')
  p.keyboard.press('ArrowRight');snap('tap')
  for i in range(4):p.keyboard.down('ArrowRight');p.wait_for_timeout(60)
  p.keyboard.up('ArrowRight');snap('hold')
  for k,key in [('undo','Control+z'),('undoAgain','Control+z'),('redo','Control+Shift+z')]:
   p.keyboard.press(key);snap(k)
  print(n,[r[k]['angles'] for k in strokes],errors,flush=True)
  path.write_text(json.dumps(r))
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for n in sys.argv[1:] or cfg:test(b,n)
  b.close()

