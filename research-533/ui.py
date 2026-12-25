from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-530').resolve()))
from directed import *
files=sorted((root/'outputs').glob('screen-*.html'))
def controls(p):
 return p.evaluate("""()=>[...document.querySelectorAll('button,select,input,[role=button],canvas')].filter(e=>e.offsetWidth).map(e=>[e.id||e.tagName,(e.getAttribute('aria-label')||e.title||e.innerText||e.type||'').trim().slice(0,28), ...['x','y','width','height'].map(i=>Math.round(e.getBoundingClientRect()[i]))])""")
if __name__=='__main__':
 with browser() as b:
  for i,f in enumerate(files):
   with application(b,f,1280) as (tab,errors):
    p=tab();p.wait_for_timeout(800)
    Path(f'{i}.json').write_text(json.dumps(controls(p)))
    print(i,f.stem,flush=True)
