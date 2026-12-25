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
tasks={k:get(root/'brief.txt').strip() for k in ['show1','show2']}
models=['gpt-6.3-astra','gpt-6.2-sol']
plan=[(k,m,a) for k in tasks for m in models for a in ['control','prior','nudge']]
def prompt(name):return tasks[name]
def expand(hint):
 with zipfile.ZipFile(archive) as z:
  parts=z.read('ux-instinct/references/commands.md').decode().split('\n\n')
 picked=[]
 for cue,start in [('BOTH texts','Open two tabs before typing.'),('Arrow keys','For independent parts,'),('unchanged since press','If drafts can sync'),('unchanged since press','Test an idle tab visit'),('unchanged since press','After a replacement,')]:
  if cue in hint:
   v,=[a.strip() for a in parts if a.strip().startswith(start)]
   picked.append(v)
 assert len(picked)==5
 return '\n\n'.join([hint]+picked)
def sign():
 return dict(guide=sha(guide),plan=plan,files={k:sha((root/k).read_bytes()) for k in ['study.py','protocol.md','brief.txt','host.py','fix/route.py','fix/library.json','revised.txt','prior/route.py','prior/library.json','prior.txt','launch.py']},prompts={k:sha(prompt(k).encode()) for k in tasks})
def generate(name,model,arm):
 stem=out/f"{name}-{model.split('-')[-1]}-{arm}"
 if stem.with_suffix('.json').exists():return
 digest=read(root/'freeze.json')
 assert json.loads(json.dumps(sign()))==digest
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
    for n in ['route.py','library.json']:(folder/n).write_bytes((root/('prior' if arm=='prior' else 'fix')/n).read_bytes())
   event=subprocess.check_output([sys.executable,str(folder/'route.py'),'hook-inline'],cwd=p,input=json.dumps(dict(prompt=msg)),encoding='utf8')
   hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')


   if arm=="nudge":hint=expand(hint)
   assert hint==get(root/('prior.txt' if arm=='prior' else 'revised.txt')).strip()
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
 path=root/'freeze.json'
 sig=json.dumps(sign(),indent=2)
 if not path.exists():path.write_text(sig)
 assert get(path)==sig
 for args in plan:



  if len(sys.argv)>3 and args[2]!=sys.argv[3]:continue


  if len(sys.argv)>1 and not args[1].endswith(sys.argv[1]):continue
  if len(sys.argv)>2 and args[0]!=sys.argv[2]:continue
  generate(*args)
  meta=read(out/f"{args[0]}-{args[1].split('-')[-1]}-{args[2]}.json")
  if not meta['valid']:print(meta.get('errors'));break

















