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
plan=[(k,m,a) for k in tasks for m in models for a in (['control','nudge'] if (k=='show1')==m.endswith('astra') else ['nudge','control'])]
def prompt(name):return tasks[name]
def sign():
 return dict(guide=sha(guide),plan=plan,files={k:sha((root/k).read_bytes()) for k in ['study.py','protocol.md','brief.txt','host.py','fix/route.py','fix/library.json','revised.txt']},prompts={k:sha(prompt(k).encode()) for k in tasks})
def generate(name,model,arm):
 stem=out/f"{name}-{model.split('-')[-1]}-{arm}"
 old=root.parent/'research-295'
 assert sha((old/'brief.txt').read_bytes())==sha((root/'brief.txt').read_bytes())
 ctrl=old/'outputs'/f"{name}-{model.split('-')[-1]}-control.json"
 meta=read(ctrl)
 assert meta['model']==model and meta['valid'] and not meta['hint'] and meta['arm']=='control'
 assert meta['prompt']==sha(prompt(name).encode()) and meta['output']==sha(ctrl.with_suffix('.html').read_bytes())
 if arm=='control':
  for ext in ['.html','.json']:
   target=stem.with_suffix(ext)
   if not target.exists():shutil.copyfile(ctrl.with_suffix(ext),target)
   assert target.read_bytes()==ctrl.with_suffix(ext).read_bytes()
  return
 if stem.with_suffix('.json').exists():return
 digest=read(root/'freeze.json')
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
    for n in ['route.py','library.json']:(folder/n).write_bytes((root/'fix'/n).read_bytes())
   event=subprocess.check_output([sys.executable,str(folder/'route.py'),'hook-inline'],cwd=p,input=json.dumps(dict(prompt=msg)),encoding='utf8')
   hint=json.loads(event or '{}').get('hookSpecificOutput',{}).get('additionalContext','')

   assert hint==get(root/'revised.txt').strip()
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
  if args[2]=='nudge':generate(args[0],args[1],'control')
  generate(*args)
  meta=read(out/f"{args[0]}-{args[1].split('-')[-1]}-{args[2]}.json")
  if not meta['valid']:print(meta.get('errors'));break












