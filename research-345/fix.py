from pathlib import Path
import sys
here=Path.cwd()
sys.path.insert(0,str(here.parent/'research-343'))
from rotate import *
def repair(f):
 d=matches(f)
 raw=get(f)
 a='precision mediump float;'
 assert raw.count(a)==1
 s=raw.replace(a,'precision highp float;')
 assert s.replace('precision highp float;',a)==raw
 path=here/f.name
 path.write_text(s,encoding='utf8')
 meta=dict(output=sha(path.read_bytes()),original=d['output'])
 path.with_suffix('.json').write_text(json.dumps(meta))
 return path
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('show2-sol*.html')):
   h=repair(f)
   with application(b,h,1280) as (tab,errors):
    p=tab();p.wait_for_timeout(720)
    top(p,f.stem)
    d=view(p,f.stem,'top',here/(h.stem+'.top.jpg'))
    print(f.stem,d['bounds'],d['blue'],errors)
    h.with_suffix('.scout').write_text(json.dumps(d))
  b.close()
