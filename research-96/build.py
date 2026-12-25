from pathlib import Path
import sys,hashlib,json
here=Path.cwd()
prev=here.parent/'research-95'
sys.path.insert(0,str(prev))
import trials as t
from common import application,read,get,matches,sync_playwright,render,sha
bridge=get(here/'field.js')
files={}
cfg=read(prev/'selectors.json')
for name in cfg:
 src=prev/'outputs'/(name+'.html')
 matches(src)
 raw=get(src)
 astro='astra' in name
 start,end=('function bind(','function artwork(') if astro else ('function bindHistory(','function node(')
 s=raw[:raw.index(start)]+bridge+'\n'+raw[raw.index(end):].replace(start[9:],'editDocument(')
 s=s.replace('document.activeElement===field','v.composerSlot.contains(document.activeElement)')
 s=s.replace('</style>','@media(max-width:680px){:root{--notes-height:300px}}iframe[data-kind]:focus-within{outline:2px solid #6473a4;outline-offset:-2px}</style>',1)
 dst=here/'outputs'/name.replace('scoped','native')
 files[name]=[src,dst.with_suffix('.html')]
 if __name__=='__main__':
  files[name][1].write_text(s,encoding='utf8')
  dst.with_suffix('.json').write_text(json.dumps(dict(source=sha(src.read_bytes()),output=sha(files[name][1].read_bytes()),bridge=sha(bridge.encode()))))
def elem(p,k):
 if k in ['note','msg']:return p.locator('iframe[data-kind='+k+']:visible').first.content_frame.locator('textarea')
 return p.locator(t.cfg[k]).first
if __name__=='__main__':
 t.elem=elem
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for key,(_,f) in files.items():
   t.cfg=cfg[key]
   with application(b,f,1280) as (tab,errors):
    p=tab()
    p.wait_for_timeout(640)
    print(key,errors,len(p.frames),[x.title() for x in p.frames],flush=True)
    print(p.evaluate("Array.from(document.querySelectorAll('iframe'),e=>[e.title,e.offsetWidth,e.offsetHeight])"))
    if len(p.frames)>1:
     print(t.note(p).input_value()[:20],flush=True)
     p.screenshot(path=f.with_suffix('.jpg'))
  b.close()

