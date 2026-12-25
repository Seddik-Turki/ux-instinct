from pathlib import Path
import json,hashlib,sys,re,csv
root=Path.cwd()
sys.path.insert(0,str(root.parent/'research-63'))
from buildreview import render
from extra import application,sync_playwright
get=lambda p:p.read_text(encoding='utf8')
read=lambda p:json.loads(get(p))
sha=lambda b:hashlib.sha256(b).hexdigest()
out=root/'outputs'
out.mkdir(exist_ok=True)
selectors=read(root.parent/'research-84/selectors.json')
if (root/'selectors.json').exists():selectors.update(read(root/'selectors.json'))
labels={'folio':['Salt Line','Low Light'],'radio':['Studio','Booth']}
marks=['Cobalt 481','Amber 269']
def source(app,m,arm):
 n=(82 if arm=='control' else 83) if app=='folio' else 84
 code='patched' if arm=='inline' and app=='radio' else arm
 f=root.parent/f'research-{n}/outputs/{app}-{m}-{code}.html'
 if arm=='revised':f=root.parent/'research-89/outputs'/f'{app}-{m}-revised.html'
 if arm in ('recovery','durable'):f=out/f'{app}-{m}-{arm}.html'
 meta=read(f.with_suffix('.json'))
 assert sha(f.read_bytes())==meta['output']
 assert sha(get(root.parent/f'research-{max(n,83)}/brief.txt').strip().encode())==meta['prompt']
 return f,meta
def field(p):return p.locator('textarea:visible').first
def pick(p,f,i):
 label=labels[f.stem.split('-')[0]][i]
 if f.stem.startswith('radio'):
  target=p.locator(selectors[f.stem]['room']).filter(has_text=re.compile(label,re.I)).first
 else:
  target=p.get_by_role('button',name=re.compile(label,re.I)).first
  if not target.count():target=p.get_by_text(re.compile(label,re.I)).first
 target.click(timeout=2400)
 p.wait_for_timeout(230)
def view(p,f):
 if f.stem.startswith('radio'):return p.locator(selectors[f.stem]['log']).first.inner_text()
 return field(p).input_value()
def counts(p,f):
 s=view(p,f)
 return [s.count(mark) for mark in marks]



