from pathlib import Path
import json,hashlib,tempfile,zipfile,re
from html.parser import HTMLParser
root=Path(__file__).resolve().parent
def read(f):return json.loads(f.read_text(encoding='utf8'))
sha=lambda b:hashlib.sha256(b).hexdigest()
assert len(read(root/'audit.json'))==27 and all(r['verified'] for r in read(root/'audit.json'))
items={}
def add(n,*fs):
 for f in fs:items[f'research-{n}/'+f]=(root.parent/f'research-{n}'/f).read_bytes()
add(58,'Start.html','Review.html','Repaired.html','Results.html','Conflict.html','Ballots.html','protocol.md','README.md','outcomes.csv','change.csv','pilot/press-astra-draft1280.png','pilot/sound-sol-draft1280.png','pilot/stage-sol-draft1280.png')
add(60,'Compare.html','README.md','map.txt')
add(61,'Review.html','Resume.html','README.md')
add(62,'UX-Instinct-v2.15.0-preview.zip')
items['Start.html']=b'<!doctype html><html lang=en><meta charset=utf-8><title>UX Instinct</title><meta http-equiv=refresh content="0;url=research-58/Start.html"><a href="research-58/Start.html">Open blind review</a></html>'
items['README.md']=b"""# UX Instinct study

Extract the entire ZIP before opening Start.html in a desktop browser. Compare the designs, try the interactions and export each ballot before revealing the labels. The main app trial used the 2.14.0 preview. The optional package in research-62 is the later 2.15.0 preview. No installation is needed for the reviews.

- [Blind app review](research-58/Start.html)
- [Topic selection](research-60/Compare.html)
- [Project setup comparison](research-61/Review.html)
- [Cursor recovery](research-61/Resume.html)
"""
items['manifest.json']=json.dumps({k:sha(v) for k,v in items.items()},indent=2).encode()
path=root/'UX-Instinct-58-62-Review.zip'
with zipfile.ZipFile(path,'w') as z:
 for k,v in sorted(items.items()):
  assert all(s not in v.lower() for s in [b'codex_thread_id',b'c:\\users',b'c:/users',b'session-allow-credits',b'codexquotaguard'])
  z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
class Links(HTMLParser):
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ('href','src') and v and not v.startswith('#'):
    assert not v.startswith(('http:', 'https:', 'file:', '/')),v
    assert (current.parent/v).is_file(),v
with tempfile.TemporaryDirectory() as tmp:
 with zipfile.ZipFile(path) as z:
  assert not z.testzip()
  z.extractall(tmp)
 d=Path(tmp)
 for k,v in read(d/'manifest.json').items():
  current=d/k
  assert sha(current.read_bytes())==v
  if k.endswith('.html'):Links().feed(current.read_text(encoding='utf8'))
 from playwright.sync_api import sync_playwright
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in (390,1280):
   p=b.new_page(offline=True,viewport=dict(width=w,height=860))
   p.set_default_timeout(6000)
   p.goto((d/'Start.html').as_uri())
   p.click('.primary')
   p.wait_for_selector('#trial option',state='attached')
   assert p.locator('#trial option').count()==12
   for k,count in [('58/Conflict',4),('58/Repaired',2),('61/Resume',2),('61/Review',4)]:
    p.goto((d/('research-'+k+'.html')).as_uri())
    assert p.locator('#trial option').count()==count
   p.goto((d/'research-58/Results.html').as_uri())
   assert p.locator('details').count()==13
   p.evaluate("document.querySelectorAll('details').forEach(x=>x.open=true)")
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   p.close()
  b.close()
print(path.name,len(items),path.stat().st_size,sha(path.read_bytes()))
