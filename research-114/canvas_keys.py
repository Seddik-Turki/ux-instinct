from navigation import *
def selected(p,f,r):
 x,y=points(f)
 s=r['start']=coordinates(p)
 p.mouse.click(x,y)
 t=r['selected']=coordinates(p)
 r['clickStable']=s==t
 r['focus']=p.evaluate("document.activeElement.tagName")
 r['scroll']=p.evaluate('scrollY')
 a=r['right']=key(p,'ArrowRight')
 r['rightOnly']=r['clickStable'] and isolated(s,a) and a[1][0]>s[1][0]
 r['undo']=r['rightOnly'] and key(p,'Control+z')==s
 r['redo']=r['undo'] and key(p,'Control+Shift+z')==a
 r['noScroll']=p.evaluate('scrollY')==r['scroll']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if not f.with_suffix('.1280').exists():continue
  dest=f.with_suffix('.canvasKeys')
  if dest.exists():continue
  matches(f)
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:selected(setup(tab),f,r)
   except Exception as exc:r['issue']=repr(exc)[:135]
   dest.write_text(json.dumps(r))
   print(f.stem,r.get('clickStable'),r.get('rightOnly'),r.get('undo'),r.get('issue'),flush=True)
 b.close()
