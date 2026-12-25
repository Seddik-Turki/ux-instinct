from compare import *
count=0
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for width in [390,1280]:
  p=b.new_page(viewport=dict(width=width,height=860))
  p.set_default_timeout(8900)
  assert p.goto('http://127.0.0.1:48731/248/Review').ok
  p.click('summary')
  side=p.evaluate("sides[index]")
  for key in sorted(shots[0]):
   lang,w=key.split('-')
   p.select_option('#phoneW',w)
   p.select_option('#phoneL',lang)
   p.wait_for_function("Array.from(document.querySelectorAll('#captures img')).every(x=>x.complete&&x.naturalWidth)")
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
   for j in range(2):
    assert p.locator('#captures img').nth(j).get_attribute('src')==shots[int(j==side)][key]
    count+=1
  for j in range(2):
   p.click('#solo'+'AB'[j])
   fr=p.locator('#panels>section>iframe').nth(j).content_frame
   fr.locator('button.episode-tab').nth(1).click()
   assert fr.locator('button.episode-tab').nth(1).get_attribute('aria-current')=='true'
   fr.locator('#arabic').click()
   p.wait_for_timeout(430)
   assert fr.locator('html').get_attribute('dir')=='rtl'
  p.close()
 b.close()
 assert count==40
 Path('verification.json').write_text(json.dumps(dict(placements=count,live=4)))
