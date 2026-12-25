from loomcheck import *
def overlap(tab,r):
 a,b=tab(),tab()
 room(b,'Fitting')
 room(a,'Cutting')
 switch(a).click()
 field(a).fill('Thread 603')
 send(a)
 a.wait_for_timeout(480)
 r['initial']=body(a).count('Thread 603')
 r['otherView']=body(b)[:180]
 if not body(b).startswith('Wardrobe') or 'fitting' not in body(b).lower():
  r['roomChanged']=True
  room(b,'Fitting')
 field(b).fill('Pattern 961')
 b.wait_for_timeout(800)
 a.close()
 b.close()
 q=tab()
 room(q,'Fitting')
 r['other']=field(q).input_value()=='Pattern 961'
 r['private']='Thread 603' not in body(q)
 room(q,'Cutting')
 r['after']=body(q).count('Thread 603')
 r['state']=body(q)[-160:]
 r['both']=r['initial']==r['after']==1 and r['other'] and r['private']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted((root/'valid').glob('loom-*.html')):
  dest=f.with_suffix('.overlap')
  if dest.exists():continue
  r={}
  try:
   with application(b,f,1280) as (tab,errors):
    r['errors']=errors
    overlap(tab,r)
  except Exception as e:r['review']=str(e)[:130]
  dest.write_text(json.dumps(r,indent=2))
  print(f.stem,r.get('both'),r.get('after'),r.get('other'),r.get('review'),flush=True)
 b.close()
