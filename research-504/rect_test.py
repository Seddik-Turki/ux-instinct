from common import *
with sync_playwright() as driver:
 b=driver.chromium.launch(channel='msedge')
 p=b.new_page(offline=True)
 for count in (1,2):
  p.set_content('<style>div{position:absolute;left:10px;top:8px;font:16px Arial;white-space:nowrap;width:122px;text-overflow:ellipsis;overflow:hidden}</style>'+'<div>Same label repeated for layout test</div>'*count)
  r=p.evaluate(get(root/'visible.js'))
  print(count,r['selfHits'],r['total'])
  assert (r['total']>0)==(count==2)
  assert r['rawTotal']==r['selfHits']+r['total'] and r['selfHits']>=count
 b.close()
