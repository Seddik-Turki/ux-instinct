from real import *
def test(b,f):
 with application(b,f,1280) as (tab,errors):
  p=tab()
  c=p.locator('canvas').first
  def full():return p.evaluate('!!document.fullscreenElement')
  def key(e,k):
   e.press(k)
   p.wait_for_timeout(400)
   return full()
  r=dict(errors=errors,available=p.evaluate('document.fullscreenEnabled'))
  r['modified_ignored']=not key(c,'Shift+f')
  if full():p.evaluate('document.exitFullscreen()')
  r['entered']=key(c,'f')
  if r['entered']:
   r['contains_canvas']=c.evaluate('e=>document.fullscreenElement.contains(e)')
   r['exited']=not key(c,'f')
   if full():p.evaluate('document.exitFullscreen()')
  r['outside_ignored']=not key(p.locator('.pick').first,'f')
  return r
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows={}
 for f in sorted(out.glob('axis-*.html')):
  try:rows[f.stem]=test(b,f)
  except Exception as e:rows[f.stem]={'inconclusive':str(e)[:120]}
  print(f.stem,rows[f.stem],flush=True)
 b.close()
 (root/'fullscreen.json').write_text(json.dumps(rows,indent=2))

