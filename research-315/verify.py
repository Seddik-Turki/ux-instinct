from compare import *
checks=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=860))
  p.set_default_timeout(6200)
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  if '--prep' in sys.argv:
   p.route('**/*',lambda r:r.fulfill(body=get(lab/'Review.html'),content_type='text/html'))
   p.goto('http://127.0.0.1/')
  else:assert p.goto('http://127.0.0.1:48731/315/Review').ok
  for i in range(4):
   p.select_option('#trial',str(i))
   key=p.evaluate("records[index].id.split('-').slice(-2).join('-')")
   side=p.evaluate('sides[index]')
   p.click('summary')
   for mode in ['escape','blur']:
    p.select_option('#method',mode)
    p.focus('#nextStep')
    for ix,k in enumerate(steps):
     assert p.evaluate('step')==ix
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
     actual=p.locator('#steps tr').evaluate_all('rs=>rs.map(r=>[...r.cells].slice(1).map(c=>c.textContent))')
     for j in range(2):
      rev,arm=('310','nudge') if j==side else ('307','control')
      d=result(rev,key+'-'+arm,mode)
      assert actual[j]==p.evaluate('v=>v.map(row=>row.map(n=>n.toFixed(2)).join(", "))',d[k])
      checks.append([width,i,mode,k,j])
     p.keyboard.press('ArrowRight')
   assert not errors,errors
  p.close()
 b.close()
assert len(checks)==320
print(len(checks))
if '--prep' not in sys.argv:Path('verified.json').write_text(json.dumps(checks))
