from pathlib import Path
import sys,tempfile,shutil,json,re,hashlib
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-63'))
from discover import ask,setup,sha
out=root/'outputs'
out.mkdir(exist_ok=True)
guide=(root.parent/'research-63/atomic.md').read_bytes()
assert sha(guide)=='0b0259864e7f4d660cb5d61f308fa8d3c7cb163a3c42fa75a05af838cc1817f3'
get=lambda f:f.read_text(encoding='utf8')
read=lambda f:json.loads(get(f))
tasks={'proof':'Finish Proof for a small food magazine. Let the editor work on Soup and Bread, decide on the proposed change shown for the second line of Soup, and browse dated drafts. Save as they work.','orbit':'Finish Side A, an interactive 3D parts explorer for a turntable. Model an ivory base, black vinyl platter with an amber label, brushed steel tonearm and bright red cylindrical dial at the front right. Let visitors orbit the model, pick a component on the model or in the list, and use the controls shown.'}
models=['gpt-6.1-sol','gpt-6.2-astra']
plan=[(app,models[(i+j)%2],arm) for i in range(2) for j,app in enumerate(tasks) for arm in (['guided','control'] if i==0 else ['control','guided'])]
def prompt(name):
 return tasks[name]+'\nKeep the visual direction of the provided page. Return the complete working single HTML file in one fenced HTML block. Read-only project. No external dependencies or web access. Use only the provided synthetic local project. Here is index.html.\n'+get(root/(name+'.html'))
def sign():
 return dict(guide=sha(guide),plan=plan,files={k:sha((root/k).read_bytes()) for k in ['study.py','protocol.md','proof.html','orbit.html']},prompts={k:sha(prompt(k).encode()) for k in tasks})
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
  shutil.copyfile(root/(name+'.html'),p/'index.html')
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
 path=root/'freeze.json'
 sig=json.dumps(sign(),indent=2)
 if not path.exists():path.write_text(sig)
 assert get(path)==sig
 for args in plan:generate(*args)
