from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.append(str(base.parent/'research-497'))
from check import *
key='show1-astra-nudge'
origin=out/(key+'.html')
def patch(s):
 assert s.count('</style>')==1
 btn=next(line for line in s.splitlines() if 'id="newBottom"' in line)
 hint='<div class="compose-hint">'
 assert s.count(btn)==s.count(hint)==1
 css='.compose-hint{flex-wrap:wrap;row-gap:4px}.compose-hint .new-bottom{position:static;transform:none;flex:none;min-height:30px;margin:-7px 0;padding:0 6px;border:0;box-shadow:none;background:transparent;color:var(--ink,#333);font-weight:600}.new-bottom:hover{text-decoration:underline}.compose-hint .new-bottom:not([hidden]){display:inline-flex;align-items:center;gap:4px}.compose-hint>span:last-child{order:1}.compose-hint .new-bottom{order:2}@media(max-width:360px){.compose-hint{gap:4px}.compose-hint .new-bottom{padding:0 1px;font-size:11px}}'
 return s.replace(btn,'').replace(hint,hint+btn).replace('</style>',css+'</style>')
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
widths=[320,390,680,820,1280]
def run_case(b,name,w):
 f=version(name);path=f.parent/f'{w}.json'
 if path.exists():return
 r=dict(source=matches(f)['output'])
 with application(b,f,w) as (tab,errors):
  p=tab();p.wait_for_timeout(900);r['errors']=errors
  def snap(k):
   p.wait_for_timeout(690)
   a=r[k]=p.evaluate("""()=>{let btn=document.querySelector('#newBottom'),feed=document.querySelector('#thread'),box=btn.getBoundingClientRect(),rect=feed.getBoundingClientRect();return {visible:box.height>0,intersection:Math.max(0,rect.bottom-box.top)*(box.height>0),view:rect.height,remaining:feed.scrollHeight-feed.clientHeight-feed.scrollTop,top:feed.scrollTop,overflow:document.documentElement.scrollWidth-innerWidth,draft:document.querySelector('.composer textarea').value}}""")
   a['layout']=p.evaluate(get(root/'visible.js'))
   a['image']=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=86))
  snap('start')
  p.locator('#thread').evaluate('e=>e.scrollTop=80');snap('middle')
  insert(p,key,'chat','Proof 4\nBlue\nOrange\nWhite');snap('grow')
  if p.locator('#newBottom').is_visible():p.locator('#newBottom').click()
  snap('latest');p.locator('#thread').evaluate('e=>e.scrollTop=0');snap('back');p.close()
 path.write_text(json.dumps(r))
 print(name,w,[(k,round(r[k]['intersection']),r[k]['layout']['total'],r[k]['remaining']) for k in stages],flush=True)
if __name__=='__main__':
 setup()
 with browser() as b:
  for name in ['original','guard']:
   for w in widths:run_case(b,name,w)

