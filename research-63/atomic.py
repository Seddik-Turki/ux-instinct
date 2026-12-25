from discover import *
out=root/'shared'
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
  if variant=='atomic':
   (p/'AGENTS.md').write_bytes((root/'atomic.md').read_bytes())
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
for m in ('gpt-6.1-sol','gpt-6.2-astra'):
 assert sha(request('loom').encode())==json.loads(load(root/'exclusions.json'))['expected']
 generate('loom',m,'atomic')
