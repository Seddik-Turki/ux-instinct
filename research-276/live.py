from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=1360,height=1100))
 p.goto('http://127.0.0.1:48731/276/Review')
 p.click('#phone')
 for j,label in enumerate('AB'):
  p.click('#solo'+label)
  f=p.locator('#panels>section>iframe').nth(j).content_frame
  p.wait_for_timeout(700)
  for name in ['Orbit','Front','Right','Left','Back']:
   f.get_by_role('button',name=name,exact=True).click(timeout=4200)
   p.wait_for_timeout(640)
   d=f.locator('.hint').evaluate("""h=>[innerWidth,h.getBoundingClientRect().left,document.querySelector('.zoom').getBoundingClientRect().left-h.getBoundingClientRect().right]""")
   assert d[0]==600 and d[2]>0 and (d[1]>97)==(j==p.evaluate('sides[0]')),d
   print(label,name,d,flush=True)
 b.close()
