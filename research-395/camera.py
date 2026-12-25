import sys
from pathlib import Path
sys.path.insert(0,str(Path('../research-388').resolve()))
from common import *
f=out/'show1-astra-nudge.html'
meta=matches(f);s=get(f)
assert s.count('id="fit"')==2 and s.count('href="#fit"')==1
copy=Path('camera.html')
copy.write_text(s.replace('<symbol id="fit"','<symbol id="icon-fit"').replace('href="#fit"','href="#icon-fit"'),encoding='utf8')
copy.with_suffix('.json').write_text(json.dumps(dict(parent=meta['output'],experimental=True,output=sha(copy.read_bytes()))))
result=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for src in [f,copy]:
  with application(b,src,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(900)
   v=[]
   for target in [None,'button#zoomIn','button#fit']:
    if target:p.click(target)
    p.wait_for_timeout(410)
    v.append(p.locator('#zoomText').inner_text())
   result.append(v);print(src.name,v,errors)
 b.close()
Path('zoom.json').write_text(json.dumps(result))
assert result==[['100%','110%','110%'],['100%','110%','100%']]
