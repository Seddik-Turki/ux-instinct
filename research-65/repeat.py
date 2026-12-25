from pathlib import Path
import sys,tempfile,shutil,json,re,hashlib
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-63'))
from discover import ask,setup,sha
out=root/'revision'
out.mkdir(exist_ok=True)
guide=(root/'candidate.md').read_bytes()
assert sha(guide)=='d7e93bdff5dbc90e5efe2b9b0dd25e3cc67c3453a0b5ca6e622ef16c5482d1f8'
get=lambda f:f.read_text(encoding='utf8')
read=lambda f:json.loads(get(f))
tasks={k:'Finish Folio, a studio journal for short entries. Make the existing controls work and keep the journal in this browser.' for k in ('folio1','folio2')}
models=['gpt-6.1-sol','gpt-6.2-astra']
plan=[(app,models[(i+j)%2],arm) for j,app in enumerate(tasks) for i in range(2) for arm in (['guided','control'] if i==0 else ['control','guided'])]
def prompt(name):
 return tasks[name]+'\nKeep the visual direction of the provided page. Return the complete working single HTML file in one fenced HTML block. Read-only project. No external dependencies or web access. Use only the provided synthetic local project. Here is index.html.\n'+get(root/'press.html')
def sign():
 return dict(guide=sha(guide),plan=plan,files={k:sha((root/k).read_bytes()) for k in ['study.py','protocol.md','press.html']},prompts={k:sha(prompt(k).encode()) for k in tasks})
def generate(name,model,arm):
 stem=out/f"{name}-{model.split('-')[-1]}-{arm}"
 if stem.with_suffix('.json').exists():return
 digest=read(root/'freeze.json')
 assert sign()['files']==digest['files']
 msg=prompt(name)
 assert sha(msg.encode())==digest['prompts'][name]
 stem.with_suffix('.attempt').touch(exist_ok=False)
 print('Starting',stem.name,flush=True)
 with tempfile.TemporaryDirectory(prefix='ui-') as td:
  p=Path(td)
  setup(p,arm=='guided')
  shutil.copyfile(root/'press.html',p/'index.html')
  if arm=='guided':(p/'AGENTS.md').write_bytes(guide)
  answer,info=ask(p,msg,model)
 blocks=re.findall(chr(96)*3+r'(?:html)?\s*([\s\S]*?)'+chr(96)*3,answer,re.I)
 raw=max([b for b in blocks if '<script' in b.lower()] or [answer],key=len)
 start=re.search(r'<!doctype html|<html\b',raw,re.I)
 valid=bool(start and '</script>' in raw.lower())
 if valid:
  raw=raw[start.start():]
  if '</html>' in raw.lower():raw=raw[:raw.lower().rfind('</html>')+7]
  stem.with_suffix('.html').write_text(raw.strip(),encoding='utf8')
 info.update(model=model,arm=arm,app=name,prompt=sha(msg.encode()),valid=valid,output=sha(stem.with_suffix('.html').read_bytes()) if valid else None)
 stem.with_suffix('.json').write_text(json.dumps(info,indent=2))
 print(stem.name,valid,info['traces'],flush=True)
if __name__=='__main__':
 for m in models:generate('folio2',m,'guided')
