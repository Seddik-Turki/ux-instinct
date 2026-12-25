from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.append(str(base.parent/'research-497'))
from check import *
key='show2-astra-nudge'
origin=out/(key+'.html')
def patch(s):
 assert s.count('</style>')==1
 return s.replace('</style>','.jump{position:static;align-self:center;transform:none;flex:none;margin:4px auto 8px}\n</style>')
def version(name):return base/name/(key+'.html')
def setup():
 for name in ['original','guard']:
  f=version(name);f.parent.mkdir(exist_ok=True)
  meta=matches(origin)
  data=origin.read_bytes() if name=='original' else patch(get(origin)).encode()
  if not f.exists():
   f.write_bytes(data)
   meta.update(parent=meta['output'],output=sha(data),prototype=True)
   f.with_suffix('.json').write_text(json.dumps(meta))
  assert matches(f)['parent']==matches(origin)['output'] and f.read_bytes()==data
stages={'start':'Open conversation','middle':'Scroll 80 pixels','grow':'Expand draft','latest':'Latest messages','back':'Return to top'}
widths=[390,680,1280]
def run_case(b,name,w):
 f=version(name);path=f.parent/f'{w}.json'
 if path.exists():return
 r=dict(source=matches(f)['output'])
 with application(b,f,w) as (tab,errors):
  p=tab();p.wait_for_timeout(900);r['errors']=errors
  def snap(k):
   p.wait_for_timeout(690)
   a=r[k]=p.evaluate("""()=>{let btn=document.querySelector('#jump'),feed=document.querySelector('#feed'),box=btn.getBoundingClientRect(),rect=feed.getBoundingClientRect();return {visible:box.height>0,intersection:Math.max(0,rect.bottom-box.top)*(box.height>0),view:rect.height,remaining:feed.scrollHeight-feed.clientHeight-feed.scrollTop,top:feed.scrollTop,overflow:document.documentElement.scrollWidth-innerWidth,draft:document.querySelector('.composer textarea').value}}""")
   a['layout']=p.evaluate(get(root/'visible.js'))
   a['image']=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=86))
  snap('start')
  p.locator('#feed').evaluate('e=>e.scrollTop=80');snap('middle')
  insert(p,key,'chat','Proof 4\nBlue\nOrange\nWhite');snap('grow')
  if p.locator('#jump').is_visible():p.locator('#jump').click()
  snap('latest');p.locator('#feed').evaluate('e=>e.scrollTop=0');snap('back');p.close()
 path.write_text(json.dumps(r))
 print(name,w,[(k,round(r[k]['intersection']),r[k]['layout']['total'],r[k]['remaining']) for k in stages],flush=True)
if __name__=='__main__':
 setup()
 with browser() as b:
  for name in ['original','guard']:
   for w in widths:run_case(b,name,w)

