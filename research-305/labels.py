from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-284'))
from test import *
check=get(lab.parent/'research-303/scout.py').split('check=r"""')[1].split('"""')[0]
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(lab.glob('show*-control.html')):
  for raw in [out/f.name,f]:
   for w,h in [(568,320),(667,375),(720,360)]:
    with application(b,raw,w) as (tab,errors):
     p=tab()
     p.set_viewport_size(dict(width=w,height=h))
     p.wait_for_timeout(830)
     row=dict(build=f.stem,patched=f==raw,width=w,source=sha(raw.read_bytes()),**p.evaluate(check))
     row['clipped']=p.evaluate("""()=>[...document.querySelectorAll('button,[role=button]')].filter(e=>e.clientWidth && (e.scrollWidth>e.clientWidth+2||e.scrollHeight>e.clientHeight+2)).map(e=>e.textContent.trim().slice(0,36))""")
     assert not errors
     rows.append(row)
     print(w,f==raw,row['hits'],row['overflow'],row['clipped'],flush=True)
 b.close()
Path('labels.json').write_text(json.dumps(rows,indent=2))

