from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for v in sys.argv[1:]:
  for w in [390,1280]:
   p=b.new_page(viewport={'width':w,'height':870})
   assert p.goto('http://127.0.0.1:48731/'+v).ok
   p.focus('#both')
   for key,expect in [('ArrowLeft','soloA'),('ArrowRight','soloB'),('Shift+ArrowLeft','soloB'),('Home','both')]:
    p.keyboard.press(key)
    assert p.evaluate('document.activeElement.id')==expect
    assert p.locator('#'+expect).get_attribute('aria-pressed')=='true'
   fr=p.locator('#panels>section>iframe').first.content_frame
   fr.locator('body').filter(has_text='Lantern').wait_for(state='visible',timeout=15000)
   fr.locator('body').evaluate("e=>{const t=document.createElement('textarea');t.id='scopeProbe';t.value='abc';e.append(t);t.focus();t.setSelectionRange(1,1)}")
   p.keyboard.press('ArrowRight')
   assert fr.locator('#scopeProbe').evaluate('e=>e.selectionStart')==2
   assert p.locator('#both').get_attribute('aria-pressed')=='true'
   p.close()
   print(v,w,'active toolbar, nested caret passed',flush=True)
 b.close()
