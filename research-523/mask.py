import sys,random
from pathlib import Path
sys.path.insert(0,str(Path('../research-518').resolve()))
from jobs import *
from playwright.sync_api import sync_playwright
assert not Path('manifest.json').exists()
rows=[]
for n,run,model,arm,f,r in jobs():
 paths=[here/'frames'/f'{n}-{f.stem}-{w}.jpg' for w in (1280,390)]
 for p in paths:
  assert sha(p.read_bytes())==read(p.with_suffix('.json'))['image']
 rows.append(dict(n=n,model=model,run=run,arm=arm,images=[p.as_uri() for p in paths]))
assert len(rows)==36
random.SystemRandom().shuffle(rows)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(viewport=dict(width=849,height=430),offline=True)
 for i,r in enumerate(rows,1):
  page=Path('pair.html')
  page.write_text('<body style="display:flex;margin:0;gap:14px;background:#888;align-items:center">'+''.join(f'<img width="{w}" src="{u}">' for w,u in zip([640,195],r['images'])))
  p.goto(page.resolve().as_uri())
  assert p.evaluate('()=>Array.from(document.images).every(i=>i.naturalWidth)')
  r['preview']=sha(p.screenshot(path=f'{i}.png'))
 b.close()
Path('manifest.json').write_text(json.dumps(rows))
