from pathlib import Path
import sys
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'research-442'))
from check import *
examples={'wings':(437,'show1-sol-control','top'),'sunyard':(442,'show2-sol-prior','location')}
def make(name):
 number,n,token=examples[name]
 d=base/name;d.mkdir(exist_ok=True)
 orig=base.parent/('research-'+str(number))/'outputs'/(n+'.html')
 raw=orig.read_bytes()
 assert sha(raw)==read(orig.with_suffix('.json'))['output']
 assert raw.count(b'<script>')>=1 and raw.count(b'</script>')==1
 scoped=raw.replace(b'<script>',b'<script>\n(()=>{\n',1).replace(b'</script>',b'\n})();\n</script>')
 for key,data in [('original',raw),('scoped',scoped)]:
  f=d/(key+'.html')
  if not f.exists():f.write_bytes(data)
  assert f.read_bytes()==data
  f.with_suffix('.json').write_text(json.dumps(dict(output=sha(data),source=sha(raw))))
def run(b,name,key,width):
 f=base/name/(key+'.html')
 loc=base/name/(key+str(width))
 if loc.with_suffix('.json').exists():return
 with application(b,f,width) as (tab,errors):
  p=tab();p.wait_for_timeout(1450)
  pic=p.screenshot(path=loc.with_suffix('.jpg'),quality=84)
  r=dict(sha=sha(pic),source=sha(f.read_bytes()),errors=errors,overflow=p.evaluate('document.documentElement.scrollWidth-innerWidth'))
  r['frames']=[frame.evaluate("""()=>[document.title,[...document.querySelectorAll('input,textarea,iframe,button,[contenteditable],[role=slider],canvas')].map(e=>[e.tagName,e.id,e.getAttribute('aria-label')||e.title||e.innerText.slice(0,20),e.getClientRects().length])]""") for frame in p.frames]
  print(name,key,width,errors[:2],len(p.frames),flush=True)
  loc.with_suffix('.json').write_text(json.dumps(r))
if __name__=='__main__':
 with browser() as b:
  for name in examples:
   make(name)
   for w in [1280,390,680]:
    for key in ['original','scoped']:run(b,name,key,w)

