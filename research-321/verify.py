from compare import *
rows=[]
def inspect(p,patch,w):
 p.wait_for_timeout(480)
 table=p.locator('.timeline')
 a=table.aria_snapshot()
 assert 'No work scheduled' in a
 r=p.evaluate("""()=>{
  const panel=document.querySelector('.schedule-scroller'),page=document.scrollingElement;
  const last=document.querySelector('thead th:last-child');
  page.scrollLeft=240;
  const drift=page.scrollLeft;
  page.scrollLeft=0;
  panel.scrollLeft=9999;
  const r=panel.getBoundingClientRect(),q=last.getBoundingClientRect();
  return {w:innerWidth,drift,slide:panel.scrollLeft,right:q.right<=r.right+1,left:q.left>=r.left-1}
 }""")
 r.update(patch=patch,aria=sha(a.encode()))
 assert r['w']==w and r['right'] and r['left'] and (r['slide']>0 or w>=600),r
 assert r['drift']==(0 if patch else max(0,446-w)),r
 rows.append(r)
 return a
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 if '--native' in sys.argv:
  for w in [320,390,440,441,460,600,1280]:
   items=[]
   for patch,f in enumerate([original,fixed]):
    with application(b,f,w) as (tab,errors):
     items.append(inspect(tab(),patch,w))
     assert not errors
   assert items[0]==items[1]
 else:
  for width in [390,1280]:
   p=b.new_page(viewport=dict(width=width,height=836))
   p.set_default_timeout(5000)
   if '--prep' in sys.argv:
    p.route('**/*',lambda r:r.fulfill(body=get(lab/'Review.html'),content_type='text/html'))
    p.goto('http://127.0.0.1/')
   else:assert p.goto('http://127.0.0.1:48731/321/Review').ok
   p.click('#both')
   side=p.evaluate('sides[index]')
   assert p.input_value('#size')=='320 × 640'
   for w,h in [(320,640),(390,640),(441,700)]:
    p.select_option('#size',label=f'{w} × {h}')
    p.wait_for_timeout(500)
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    assert len({inspect(p.locator('#panels iframe').nth(j).element_handle().content_frame(),j==side,w) for j in [0,1]})==1
   p.close()
 b.close()
print(len(rows))
Path('native.json' if '--native' in sys.argv else 'prep.json' if '--prep' in sys.argv else 'live.json').write_text(json.dumps(rows))
