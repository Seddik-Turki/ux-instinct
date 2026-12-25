from test import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 rows=[]
 for w in [390,1280]:
  p=b.new_page(viewport={'width':w,'height':880})
  p.set_default_timeout(6600)
  if len(sys.argv)>1:p.goto(Path(sys.argv[1]).resolve().as_uri())
  else:assert p.goto('http://127.0.0.1:48731/257/Review').ok
  for i in range(p.locator('#trial option').count()):
   p.select_option('#trial',str(i))
   p.wait_for_timeout(750)
   assert not p.locator('#result').inner_text().strip()
   order=p.evaluate("()=>[0,1].map(j=>records[index].id.split('-').slice(-2).join('-')+'-'+(j===sides[index]?'nudge':'control'))")
   for j,name in enumerate(order):
    p.click('#solo'+'AB'[j])
    p.wait_for_timeout(390)
    frame=p.locator('#panels>section>iframe').nth(j)
    fr=frame.content_frame
    if name=='show1-astra-control':
     assert fr.locator('#fallback').is_visible()
     rows.append([w,name,'Failed'])
     continue
    field=fr.locator(settings(name).get('name','input:not([type]):visible,input[type=text]:visible,[contenteditable=true]:visible')).first
    field.fill('Test Park')
    field.press('Tab')
    assert fr.locator('canvas:visible').first.is_visible()
    widths=[]
    for k in range(2):
     p.click('#phone')
     p.wait_for_timeout(550)
     widths.append(frame.evaluate('e=>e.clientWidth'))
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
     assert field.evaluate('e=>e.value??e.textContent')=='Test Park',(w,name,k)
     assert fr.locator('canvas:visible').first.is_visible()
    assert widths[0]<=390 and (w==390 or widths[1]>920),(widths,w,name)
    rows.append([w,name,widths])
    print(rows[-1],flush=True)
   p.click('#both')
  p.close()
 b.close()
 if len(sys.argv)==1:
  assert len(rows)==16
  Path('live.json').write_text(json.dumps(rows))
