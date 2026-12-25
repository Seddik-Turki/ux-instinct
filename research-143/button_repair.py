from pathlib import Path
import sys
base=Path('../research-142').resolve()
sys.path.insert(0,str(base))
from workflow import *
from queued import queue
name='show1-sol-nudge'
source=out/(name+'.html')
matches(source)
s=get(source)
assert s.count('form.addEventListener("submit",event => {')==1
s=s.replace('form.addEventListener("submit",event => {','if (submit) submit.addEventListener("click",event => {').replace('<button type="submit">Send</button>','<button type="button">Send</button>')
f=Path('Glasshouse-button.html').resolve()
f.write_text(s,encoding='utf8')
f.with_suffix('.json').write_text(json.dumps(dict(source=sha(source.read_bytes()),output=sha(f.read_bytes()),diagnostic=True)))
exec(get(base/'chat_history.py').split('with sync_playwright()')[0])
exec(get(base/'interrupt.py').split('with sync_playwright()')[0])
rows={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for mode in ['before','after','queue','interrupt']:
  with application(b,source if mode=='before' else f,1280) as (tab,errors):
   r=rows[mode]=dict(errors=errors)
   def instrumented():
    p=tab()
    p.on('console',lambda m:r.update(formBlocked=True) if 'sandboxed' in m.text and 'form' in m.text else None)
    return p
   if mode=='queue':queue(tab,name,r)
   elif mode=='interrupt':trial(tab,name,r)
   else:check(instrumented,name,'keys',r)
   Path('button-results.json').write_text(json.dumps(rows,indent=2))
   print(mode,r.get('formBlocked'),r.get('pass'),r.get('protected'),r.get('first'),errors,flush=True)
 b.close()
