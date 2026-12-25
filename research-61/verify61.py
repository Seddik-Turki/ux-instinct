from review import *
from playwright.sync_api import sync_playwright
import sys,csv
def test(b,w,url):
 p=b.new_page(viewport=dict(width=w,height=850),offline=True)
 p.set_default_timeout(4800)
 errors=[]
 p.on('pageerror',lambda e:errors.append((p.evaluate('records[index].id'),str(e)[:150])))
 p.goto(url)
 total=p.locator('#trial option').count()
 assert total
 result=[]
 for i in range(total):
  p.select_option('#trial',str(i))
  assert not p.locator('details').evaluate('e=>e.open')
  p.click('#design button:nth-child(2)')
  p.click('summary')
  assert p.locator('#help').inner_text()
  entry=dict(label=p.locator('option:checked').text_content(),sides=[])
  for j in range(2):
   p.click('#solo'+'AB'[j])
   f=p.locator('iframe').nth(j).content_frame
   f.locator('body').wait_for()
   p.wait_for_timeout(340)
   v=f.locator('body').evaluate("""e=>{
    const d=e.ownerDocument,c=d.querySelector('canvas');
    let visible=!!(e.innerText.trim().length>5);
    if(c&&c.getContext('2d'))visible=c.getContext('2d').getImageData(0,0,c.width,c.height).data.some((v,i)=>i%4===3&&v>0);
    return {visible,buttons:d.querySelectorAll('button').length,overflow:d.documentElement.scrollWidth>d.documentElement.clientWidth};
   }""")
   assert v['visible'] and v['buttons']>0,(i,j,v)
   entry['sides'].append(v)
  p.click('#behavior button:last-child')
  assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
  result.append(entry)
 p.click('#show')
 assert 'Setup on' in p.locator('#result').inner_text()
 def export():
  with p.expect_download() as d:p.click('#export')
  return list(csv.DictReader(d.value.path().read_text().splitlines()))
 first=export()
 assert len(first)==total and all(x['design']=='B' and x['interaction']=='Tie' and x['design_after_reveal']==x['interaction_after_reveal']=='false' for x in first)
 p.reload()
 assert export()==first
 p.select_option('#trial',str(total-1))
 assert p.locator('#show').is_disabled()
 p.click('#design button:first-child')
 assert export()[-1]['design_after_reveal']=='true'
 p.once('dialog',lambda d:d.accept())
 p.click('#clear')
 p.wait_for_function("document.querySelector('#design button[aria-pressed=true]')===null && document.querySelectorAll('#design button').length===3")
 assert all(not row['design'] and not row['interaction'] for row in export())
 for pair,msg in errors:
  assert p.url.endswith('/Review.html') and any((root/'corrections'/(pair+'-'+arm)/'start.json').exists() and msg in read(root/'corrections'/(pair+'-'+arm)/'start.json')[str(w)]['errors'] for arm in ('control','skill')),errors
 if errors:print('Recorded original app startup errors',sorted(set(errors)))
 p.close()
 return result
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  result={}
  for w in [390,1280]:
   result[w]=test(b,w,(root/'Review.html').as_uri())
   print(w,result[w],flush=True)
  b.close()
 (root/'checked.json').write_text(json.dumps(result,indent=2))


