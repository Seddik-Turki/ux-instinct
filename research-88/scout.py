from common import *
def scout(tab,r,f):
 p=tab()
 p.wait_for_timeout(600)
 r['text']=p.locator('body').inner_text()
 r['box']=p.locator('canvas').first.bounding_box()
 r['buttons']=p.locator('button').all_inner_texts()
 p.screenshot(path=f.with_suffix('.jpg'),quality=76)
 print(f.stem,r['box'],r['text'][:420],flush=True)
run(scout,'.scout')
