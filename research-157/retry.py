from pathlib import Path
s=Path('live.py').read_text().split('with sync_playwright()')[0]
exec(s.replace('[:190]','[:1100]'))
def write(p,t,s):
 t.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
 p.wait_for_timeout(360)
 t.click()
 t.press('Control+Home')
 p.keyboard.insert_text(s)
 p.wait_for_timeout(320)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=read(root/'liveReview.json')
 results=[]
 for w in [1280,390]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(7000)
  p.goto('http://127.0.0.1:48731/157/Review')
  for i in range(4):
   p.select_option('#trial',str(i))
   order=p.evaluate('()=>[0,1].map(j=>records[index].id.split("-").slice(0,2).join("-")+"-"+records[index].id.split("-")[2+Number(j===sides[index])])')
   for j,name in enumerate(order):
    if not any(r['name']==name and r['width']==w and r.get('issue') for r in rows):continue
    p.click('summary')
    if w==390:p.click('#solo'+'AB'[j])
    p.wait_for_timeout(860)
    r=try_panel(p,j,w)
    results.append(r)
    if r.get('issue'):p.screenshot(path=name+str(w)+'.png')
  p.close()
 b.close()
 Path('centered.json').write_text(json.dumps(results))
