from variants import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 checks=[]
 for w in [390,1280]:
  p=b.new_page(viewport=dict(width=w,height=860))
  p.set_default_timeout(9000)
  p.add_init_script("""Object.defineProperty(navigator,'clipboard',{value:{writeText:async s=>{window.copy=s}}})""")
  p.goto('http://127.0.0.1:48731/238/Review')
  for i in [0,1]:
   p.select_option('#trial',str(i))
   p.click('summary')
   assert p.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
   p.click('#copytext')
   text=p.locator('#sampletext').input_value()
   assert text==p.evaluate('window.copy')
   assert p.locator('#examples img').count()==4
   for j,side in enumerate('AB'):
    p.click('#solo'+side)
    p.wait_for_timeout(700)
    fr=p.locator('#panels>section>iframe').nth(j).content_frame
    fixed=p.evaluate('sides[index]')==j
    field=fr.locator('iframe.chat-frame:visible' if not i else 'iframe.chat:visible').first.content_frame.locator('textarea:visible')
    field.click()
    p.keyboard.insert_text(text)
    assert field.input_value()==text
    assert field.evaluate('e=>getComputedStyle(e).direction')==('rtl' if fixed else 'ltr')
    for k,kind in enumerate(('draft','sent')):
     img=p.locator('#examples img').nth(j*2+k)
     assert img.evaluate('async e=>{await e.decode();return e.naturalWidth>0}')
     import base64
     d=lab/'paragraphChecks' if fixed else lab.parent/'research-237/232'
     assert base64.b64decode(img.get_attribute('src').split(',')[1])==(d/(names[i]+'.'+kind+'.png')).read_bytes()
    checks.append([w,i,j])
    print(w,i,j,flush=True)
    p.click('#both')
  p.close()
 b.close()
assert len(checks)==8
Path('verified.json').write_text(json.dumps(checks))
