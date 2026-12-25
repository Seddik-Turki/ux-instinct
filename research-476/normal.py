from publish import *
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 p=b.new_page(viewport={'width':1280,'height':860})
 p.goto('http://127.0.0.1:48731/476/Review')
 p.click('#soloA');p.wait_for_timeout(1100)
 z=p.locator('#panels iframe').first.element_handle().content_frame()
 t=z.locator('#tabChat')
 p.get_by_role('button',name='Full screen A',exact=True).click()
 p.wait_for_timeout(1150)
 p.evaluate("window.hits=[];for(let k of ['pointerdown','click'])addEventListener(k,e=>hits.push([k,e.target.tagName,e.target.id,e.clientX,e.clientY]),true)")
 print(p.evaluate("[innerWidth,innerHeight,scrollY,document.elementFromPoint(1073,111)?.outerHTML.slice(0,55),document.fullscreenElement?.tagName]"),flush=True)
 z.evaluate("window.clicked=[];for(let k of ['pointerdown','click'])addEventListener(k,e=>clicked.push([k,e.target.tagName,e.target.id,e.clientX,e.clientY]),true)")
 rect=t.evaluate('e=>e.getBoundingClientRect().toJSON()')
 print(rect,t.bounding_box(),p.locator('#panels iframe').first.bounding_box(),flush=True)
 for mode in ['click','mouse','key']:
  if mode=='click':t.click(timeout=5000)
  elif mode=='mouse':p.mouse.click(rect['x']+rect['width']/2,rect['y']+rect['height']/2)
  else:t.press('Enter')
  p.wait_for_timeout(560)
  print(mode,t.get_attribute('aria-selected'),z.evaluate('clicked'),p.evaluate('hits'),flush=True)
