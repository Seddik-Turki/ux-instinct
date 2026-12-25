from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sys.argv[1:]:
  p=b.new_page(viewport=dict(width=1440,height=850));p.set_default_timeout(7000)
  assert p.goto('http://127.0.0.1:48731/'+n+'/Review').ok
  p.click('#design button >> nth=2');p.click('#openLive')
  p.click('#soloA')
  fr=p.locator('#panels iframe').first.element_handle().content_frame()
  fr.wait_for_function('document.body.innerText.length>20')
  fr.evaluate("localStorage.setItem('reopenProbe','ok');window.originalProbe=true")
  p.get_by_role('button',name='Reopen A',exact=True).click()
  p.wait_for_timeout(2650)
  print(n,fr.evaluate("[window.originalProbe,localStorage.getItem('reopenProbe')]"),p.locator('#saved').text_content(),flush=True)
  p.close()
 b.close()
