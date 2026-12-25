from discover import *
out=root/'apps'
out.mkdir(exist_ok=True)
def load(p):return p.read_text(encoding='utf8')
def request(name):
 return load(root/(name+'.txt')).strip()+'\nKeep the existing visual direction. Return the complete working single-file page in a fenced HTML block. The project is read-only. Use only synthetic local project files, no external services or dependencies. Here is index.html.\n'+load(root/(name+'.html'))
def generate(name,model,variant):
 dest=out/(name+'-'+model.split('-')[-1]+'-'+variant)
 if dest.with_suffix('.json').exists():return
 prompt=request(name)
 dest.with_suffix('.attempt').touch(exist_ok=False)
 with tempfile.TemporaryDirectory(prefix='ui-') as td:
  p=Path(td)
  setup(p,variant!='control')
  shutil.copyfile(root/(name+'.html'),p/'index.html')
  if variant=='guide':
   with zipfile.ZipFile(archive) as z:(p/'AGENTS.md').write_bytes(z.read('PROJECT-GUIDE.md'))
  if variant=='inline':
   (p/'AGENTS.md').write_bytes((root/'offline.md').read_bytes())
  answer,info=ask(p,prompt,model)
 blocks=re.findall(chr(96)*3+r'(?:html)?\s*([\s\S]*?)'+chr(96)*3,answer,re.I)
 raw=max([b for b in blocks if '<script' in b.lower()] or [answer],key=len)
 start=re.search(r'<!doctype html|<html\b',raw,re.I)
 valid=bool(start and '</script>' in raw.lower())
 if valid:
  raw=raw[start.start():]
  if '</html>' in raw.lower():raw=raw[:raw.lower().rfind('</html>')+7]
  dest.with_suffix('.html').write_text(raw.strip(),encoding='utf8')
 info.update(model=model,arm=variant,app=name,prompt=sha(prompt.encode()),valid=valid,output=sha(dest.with_suffix('.html').read_bytes()) if valid else None)
 dest.with_suffix('.json').write_text(json.dumps(info,indent=2))
 print(dest.name,valid,info['traces'],flush=True)
def run(name,order):
 freeze=root/(name+'.freeze')
 checks={k:sha((root/k).read_bytes()) for k in ['study.py','discover.py',name+'.txt',name+'.html',name+'.md']}
 if freeze.exists():assert json.loads(load(freeze))==checks
 else:freeze.write_text(json.dumps(checks,indent=2))
 for i,m in enumerate(['gpt-6.1-sol','gpt-6.2-astra']):
  for arm in (order if i==0 else order[::-1]):generate(name,m,arm)
if __name__=='__main__':
 for name in sys.argv[1:]:run(name,['portable','guide','control'])
