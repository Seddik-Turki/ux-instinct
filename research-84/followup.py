from pathlib import Path
import sys,tempfile,shutil,json,re,hashlib
root=Path(__file__).resolve().parent
from host import ask,setup,sha,archive
import zipfile,subprocess
out=root/'outputs'
out.mkdir(exist_ok=True)
guide=archive.read_bytes()
get=lambda f:f.read_text(encoding='utf8')
read=lambda f:json.loads(get(f))
tasks={'radio':get(root/'brief.txt').strip()}
models=['gpt-6.2-astra','gpt-6.1-sol']
plan=[('radio',m,'patched') for m in reversed(models)]
def prompt(name):return tasks[name]
def sign():
 return dict(guide=sha(guide),plan=plan,files={k:sha((root/k).read_bytes()) for k in ['followup.py','candidate/route.py','candidate/library.json','followup.md','protocol.md','brief.txt','host.py']},prompts={k:sha(prompt(k).encode()) for k in tasks})
def generate(name,model,arm):
 stem=out/f"{name}-{model.split('-')[-1]}-{arm}"
 if stem.with_suffix('.json').exists():return
 digest=read(root/'candidate-freeze.json')
 assert sign()['files']==digest['files']
 msg=prompt(name)
 assert sha(msg.encode())==digest['prompts'][name]

 stem.with_suffix('.attempt').touch(exist_ok=False)
 print('Starting',stem.name,flush=True)
 with tempfile.TemporaryDirectory(prefix='ui-') as td:
  p=Path(td)
  setup(p,False)

  hint=''
  if arm!='control':
   folder=p/'.codex'/'ux-instinct'
   folder.mkdir(parents=True)
   with zipfile.ZipFile(archive) as z:
    for n in ['route.py','library.json']:(folder/n).write_bytes((root/'candidate'/n).read_bytes())
   event=subprocess.check_output([sys.executable,str(folder/'route.py')],cwd=p,input=json.dumps(dict(prompt=msg)),encoding='utf8')
   hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')

   if hint:
    hint=hint.split('Then, before finishing, load local interaction checks')[0]+'Then, before finishing, apply this when relevant. '+hint.split('If tools fail, apply this when relevant. ')[1]
    assert 'python' not in hint
   assert 'IME preedit local' in hint
   if hint:msg+='\n\n'+hint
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
 path=root/'candidate-freeze.json'
 sig=json.dumps(sign(),indent=2)
 if not path.exists():path.write_text(sig)
 assert get(path)==sig
 for args in plan:
  generate(*args)
  meta=read(out/f"{args[0]}-{args[1].split('-')[-1]}-{args[2]}.json")
  if not meta['valid']:print(meta.get('errors'));break

