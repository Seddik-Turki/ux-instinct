import json,base64
from pathlib import Path
rows=json.loads(Path('final.json').read_text())
assert len(rows)==40
items=[x for x in rows if x['key'].endswith('-320-wide')]
assert len(items)==4 and all(x['angle0'] and x['angle1'] and not x['errors'] and all(x['hits']) for x in items)
def uri(p):return 'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
data=[]
for x in items:
 entry=[]
 for suffix in ['-320-wide','-320','-360','-375','-349','-349-wide','-375-wide']:
  key=x['key'].removesuffix('-320-wide')+suffix
  c=next(r for r in rows if r['key']==key)
  entry.append([c['before'],c['after'],c['same']]+[uri(Path(side+'.png') if 'show2-astra-prior' in key and suffix=='-320-wide' else Path('final',key+'-'+side+'.png')) for side in ['original','repair']])
 data.append(entry)
Path('examples.html').write_text("""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>Marquee · Layout study</title>
<style>body{font:16px/1.5 system-ui;color:#223631;background:#f4f3ed;margin:24px auto;max-width:790px;padding:0 14px}h1{font:36px Georgia;margin:0}label{display:inline-grid;gap:4px;margin:0 16px 8px 0}select{font:inherit;border:1px solid #98a29d;border-radius:7px;background:white;padding:8px;color:inherit}main{display:flex;justify-content:center;flex-wrap:wrap;gap:16px}figure{margin:0;max-width:100%}img{display:block;max-width:100%;box-shadow:0 3px 16px #1222}figcaption{font-weight:600;margin-bottom:6px}output{display:block;margin:8px 0 16px}small{letter-spacing:.12em}</style>
<small>MARQUEE / LOCAL STUDY</small><h1>Where the controls go</h1>
<p>Compare the same editor with a small CSS change. These are screenshots. Model and skill labels are hidden. This page collects no votes.</p>
<label>Example<select id=app><option>Workshop and account</option><option>Project tabs and tools</option><option>Save edition</option><option>Project switcher</option></select></label>
<label>Screen<select id=size><option>320 px · wider spacing</option><option>320 px · normal</option><option>360 px · normal</option><option>375 px · normal</option><option>349 px · normal</option><option>349 px · wider spacing</option><option>375 px · wider spacing</option></select></label>
<output id=statusline></output><main><figure><figcaption>Original</figcaption><a target=_blank><img alt="Original screen"></a></figure><figure><figcaption>Local change</figcaption><a target=_blank><img alt="Adjusted screen"></a></figure></main>
<script>const data="""+json.dumps(data)+""";function draw(){let a=app.selectedIndex,b=size.selectedIndex,[x,y,s,l,r]=data[a][b];statusline.textContent='Page overflow '+x+' → '+y+' px. '+(a===2&&!b?'Scrolled to the saved editions section.':s?'Identical opening images.':'Opening images differ.');document.querySelectorAll('img').forEach((img,i)=>{img.src=i?r:l;img.parentElement.removeAttribute('target')})}document.onchange=draw;draw()</script></html>""",encoding='utf8')
for subset in [rows,[r for r in rows if not r['key'].endswith('wide')],items]:
 print(len(subset),sum(x['before']>0 for x in subset),sum(x['after']>0 for x in subset),sum(x['same'] for x in subset))
print([r['key'] for r in rows if r['after'] or not r['same'] and not r['before']])


