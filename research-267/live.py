from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=920))
  p.set_default_timeout(4800)
  for j,label in enumerate('AB'):
   p.goto('http://127.0.0.1:48731/267/Review')
   side=p.evaluate('sides[0]')
   p.click('#solo'+label)
   fr=p.locator('#panels>section>iframe').nth(j).content_frame
   fr.locator('#roomName').click()
   card=fr.locator('.card[data-index="1"]')
   for _ in range(28):
    p.keyboard.press('Tab')
    if card.evaluate('e=>document.activeElement===e'):break
   else:raise AssertionError('Tab')
   def pose():return fr.locator('input[id^=x]').evaluate_all('es=>es.map(e=>e.value)')
   before=pose()
   p.keyboard.press('ArrowRight')
   after=pose()
   print(w,j==side,before,after,flush=True)
   assert [k for k in range(3) if before[k]!=after[k]]==[int(j==side)]
   card.get_by_text('Armchair').click()
   fr.get_by_role('button',name='Front',exact=True).click()
   p.wait_for_timeout(800)
   prev=pose()
   p.keyboard.press('ArrowRight')
   assert (pose()==prev)==(j==side)
  p.close()
 b.close()
