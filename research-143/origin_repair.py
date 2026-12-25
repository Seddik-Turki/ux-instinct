from pathlib import Path
import sys
base=Path('../research-142').resolve()
sys.path.insert(0,str(base))
from workflow import *
from queued import queue
name='show2-sol-nudge'
source=out/(name+'.html')
matches(source)
s=get(source)
a=s.index('const hostOrigin = location.origin')
b=s.index('function command(kind, action)',a)
section=s[a:b]
assert 'event.origin !== location.origin' in section
repaired=s[:a]+section.replace('location.origin','self.origin')+s[b:]
f=Path('Glasshouse-origin.html').resolve()
f.write_text(repaired,encoding='utf8')
f.with_suffix('.json').write_text(json.dumps(dict(source=sha(source.read_bytes()),output=sha(f.read_bytes()),diagnostic=True)))
s=get(base/'origin.py').replace('e=>trace','e=>window.trace??[]')
exec(s[s.index('with sync_playwright()'):].replace("Path('origin.json')","Path('origin-after.json')").replace("t.press('Enter')","t.press('Control+Enter')"))
exec(get(base/'interrupt.py').split('with sync_playwright()')[0])
rows={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for func in [queue,journey,trial]:
  with application(b,f,1280) as (tab,errors):
   r=rows[func.__name__]=dict(errors=errors)
   func(tab,name,r)
   print(func.__name__,r.get('protected'),r.get('pass'),r.get('reopen'),errors,flush=True)
   Path('origin-recovery.json').write_text(json.dumps(rows,indent=2))
 b.close()

