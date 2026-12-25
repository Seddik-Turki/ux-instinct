from compare import *
count=0
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=850))
  p.set_default_timeout(7800)
  errors=[]
  p.on('pageerror',lambda error:errors.append(str(error)))
  assert p.goto('http://127.0.0.1:48731/246/Review').ok
  p.click('summary')
  side=p.evaluate('sides[index]')
  for key,steps in cues.items():
   p.select_option('#method',key)
   p.focus('#nextStep')
   for i,step in enumerate(steps):
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    values=p.locator('#steps tr').evaluate_all("rows=>rows.map(row=>Array.from(row.cells,c=>c.textContent))")
    for j in range(2):
     ref=traces[int(j==side)][key][i]
     assert values[j]==['AB'[j]]+[', '.join(format(v,'.2f') for v in pos) for pos in ref]
     count+=1
    if i+1<len(steps):p.keyboard.press('ArrowRight')
   assert ' m from the preview' in p.locator('#distance').inner_text()
  for j in range(2):
   p.click('#solo'+'AB'[j])
   p.wait_for_timeout(700)
   fr=p.locator('#panels>section>iframe').nth(j).content_frame
   assert fr.locator('canvas:visible').first.is_visible()
   assert 'capsule' in fr.locator('body').inner_text().lower()
  assert not errors,errors
  p.close()
 b.close()
 assert count==160
 Path('verification.json').write_text(json.dumps(dict(rows=count,panels=4)))
 print(count)
