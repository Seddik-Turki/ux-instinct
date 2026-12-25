from narrow import *
def capture(tab,r,f):
 p=tab()
 p.wait_for_timeout(600)
 r['overflow']=p.evaluate('document.documentElement.scrollWidth>innerWidth')
 r['canvas']=p.locator('canvas').first.bounding_box()
 r['body']=p.evaluate('document.documentElement.scrollHeight')
 p.screenshot(path=f.with_suffix('.mobile.jpg'),quality=79,full_page=True)
run(capture,'.mobile')
