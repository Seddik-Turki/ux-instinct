from pathlib import Path
import sys,tempfile,shutil,json,re,hashlib
root=Path(__file__).resolve().parent
from host import ask,setup,sha,archive,check_quota
import zipfile,subprocess
out=root/'outputs'
out.mkdir(exist_ok=True)
guide=archive.read_bytes()
get=lambda f:f.read_text(encoding='utf8')
read=lambda f:json.loads(get(f))
tasks={'page':'Finish Margin, an article editor with proposed changes and previous versions. Let writers work on the story, decide on the proposed replacement in paragraph two and access saved versions in this browser.'}
models=['gpt-6.2-astra','gpt-6.1-sol']
plan=[('page',models[i],a) for i in range(2) for a in (['guided','control'] if not i else ['control','guided'])]
def prompt(name):
 return tasks[name]+'\nKeep the visual direction of the provided page. Return the complete working single HTML file in one fenced HTML block. Return code inline only. No external dependencies or web access. Use only the provided synthetic local project. Here is index.html.\n'+get(root/'page.html')
def sign():
 return dict(guide=sha(guide),plan=plan,files={k:sha((root/k).read_bytes()) for k in ['study.py','protocol.md','page.html']},prompts={k:sha(prompt(k).encode()) for k in tasks})
def generate(name,model,arm):
 stem=out/f"{name}-{model.split('-')[-1]}-{arm}"
 if stem.with_suffix('.json').exists():return
 digest=read(root/'freeze.json')
 assert sign()['files']==digest['files']
 msg=prompt(name)
 assert sha(msg.encode())==digest['prompts'][name]
 check_quota()
 stem.with_suffix('.attempt').touch(exist_ok=False)
 print('Starting',stem.name,flush=True)
 with tempfile.TemporaryDirectory(prefix='ui-') as td:
  p=Path(td)
  setup(p,False)
  shutil.copyfile(root/'page.html',p/'index.html')
  hint=''
  if arm!='control':
   folder=p/'.codex'/'ux-instinct'
   folder.mkdir(parents=True)
   with zipfile.ZipFile(archive) as z:
    for n in ['route.py','library.json']:(folder/n).write_bytes(z.read('package/'+n))
   event=subprocess.check_output([sys.executable,str(folder/'route.py')],cwd=p,input=json.dumps(dict(prompt=msg)),encoding='utf8')
   hint=json.loads(event)['hookSpecificOutput']['additionalContext']
   assert 'reviewedits' in hint and 'versions' in hint
   msg+='\n\n'+hint
  answer,info=ask(p,msg,model)
 blocks=re.findall(chr(96)*3+r'(?:html)?\s*([\s\S]*?)'+chr(96)*3,answer,re.I)
 raw=max([b for b in blocks if '<script' in b.lower()] or [answer],key=len)
 start=re.search(r'<!doctype html|<html\b',raw,re.I)
 valid=bool(start and '</script>' in raw.lower())
 if valid:
  raw=raw[start.start():]
  if '</html>' in raw.lower():raw=raw[:raw.lower().rfind('</html>')+7]
  stem.with_suffix('.html').write_text(raw.strip(),encoding='utf8')
 info.update(hint=hint,model=model,arm=arm,app=name,prompt=sha(prompt(name).encode()),valid=valid,output=sha(stem.with_suffix('.html').read_bytes()) if valid else None)
 stem.with_suffix('.json').write_text(json.dumps(info,indent=2))
 print(stem.name,valid,info['traces'],flush=True)
if __name__=='__main__':
 path=root/'freeze.json'
 sig=json.dumps(sign(),indent=2)
 if not path.exists():path.write_text(sig)
 assert get(path)==sig
 for args in plan:generate(*args)
