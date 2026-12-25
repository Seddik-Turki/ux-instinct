from pathlib import Path
import sys,tempfile,shutil,json,re,hashlib
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-63'))
from discover import ask,setup,sha
out=root/'outputs'
out.mkdir(exist_ok=True)
prior=(root.parent/'research-64/updated.md').read_bytes()
guide=(root.parent/'research-65/candidate.md').read_bytes()
assert sha(guide)=='d7e93bdff5dbc90e5efe2b9b0dd25e3cc67c3453a0b5ca6e622ef16c5482d1f8'
assert sha(prior)=='205fb9ddbec89e57c7ffa7b94640321d21b17548eb91b2f7a0b89bd22510eeab'
get=lambda f:f.read_text(encoding='utf8')
read=lambda f:json.loads(get(f))
tasks={'relay':'Finish Relay, a local chat simulator for two studio channels. Wire up the existing controls, including a simulated connection switch, and use localStorage as the backend.'}
models=['gpt-6.1-sol','gpt-6.2-astra']
arms=['guided','control','prior']
plan=[('relay',m,a) for i,a0 in enumerate(arms) for m,a in [(models[0],a0),(models[1],arms[2-i])]]
def prompt(name):
 return tasks[name]+'\nKeep the visual direction of the provided page. Return the complete working single HTML file in one fenced HTML block. Read-only project. No external dependencies or web access. Use only the provided synthetic local project. Here is index.html.\n'+get(root/'relay.html')
def sign():
 return dict(prior=sha(prior),guide=sha(guide),plan=plan,files={k:sha((root/k).read_bytes()) for k in ['study.py','protocol.md','relay.html']},prompts={k:sha(prompt(k).encode()) for k in tasks})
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
  setup(p,arm!='control')
  shutil.copyfile(root/'relay.html',p/'index.html')
  if arm!='control':(p/'AGENTS.md').write_bytes(guide if arm=="guided" else prior)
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
 path=root/'freeze.json'
 sig=json.dumps(sign(),indent=2)
 if not path.exists():path.write_text(sig)
 assert get(path)==sig
 for args in plan:generate(*args)
