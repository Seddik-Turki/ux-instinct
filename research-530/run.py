from freeze import *
import argparse,tempfile,re
def validated():
 manifest=json.loads((root/'freeze.json').read_text())
 if manifest!=sign():raise ValueError('Frozen study changed')
 return manifest['plan']
def extract(reply):
 blocks=re.findall(chr(96)*3+r'(?:html)?\s*([\s\S]*?)'+chr(96)*3,reply,re.I)
 raw=max([b for b in blocks if '<script' in b.lower()] or [reply],key=len)
 start=re.search(r'<!doctype html|<html\b',raw,re.I)
 if not start or '</script>' not in raw.lower() or '</html>' not in raw.lower():return ''
 return raw[start.start():raw.lower().rfind('</html>')+7].strip()
def execute(plan,ask,setup,out):
 out.mkdir(exist_ok=True)
 for j in plan:
  f=out/j['id']
  if f.with_suffix('.json').exists():
   r=json.loads(f.with_suffix('.json').read_text())
   if not r['valid'] or r['job']!=j or r['output']!=sha(f.with_suffix('.html').read_bytes()):raise ValueError('Review recorded result')
   continue
  msg,hint=message(j)
  if sha(msg.encode())!=j['digest']:raise ValueError('Prompt changed')
  with tempfile.TemporaryDirectory(prefix='ui-') as td:
   p=Path(td)
   setup(p,False)
   if hint:
    hook=p/'.codex/ux-instinct'
    hook.mkdir(parents=True)
    with zipfile.ZipFile(archive) as z:
     for n in ['route.py','library.json']:(hook/n).write_bytes(z.read('package/'+n))
    q=(root/(j['app']+'.txt')).read_text(encoding='utf8').strip()
    if route(hook,q)!=hint:raise ValueError('Hook changed')
   f.with_suffix('.attempt').touch(exist_ok=False)
   reply,info=ask(p,msg,j['model'])
  html=extract(reply)
  if html:f.with_suffix('.html').write_bytes(html.encode())
  info.update(job=j,hint=hint,valid=bool(html),output=sha(html.encode()) if html else None)
  f.with_suffix('.json').write_text(json.dumps(info,indent=2))
  print(f.name,info['valid'],flush=True)
  if not html:raise ValueError('Incomplete result')
def dry(plan):
 calls=[]
 def dummy(p,msg,model):
  calls.append((sha(msg.encode()),model))
  return '<!doctype html><html><script>void 0</script></html>',dict(traces=[])
 with tempfile.TemporaryDirectory() as t:
  out=Path(t)
  for _ in range(2):execute(plan,dummy,lambda p,flag:None,out)
  assert calls==[(j['digest'],j['model']) for j in plan]
  assert len(list(out.glob('*.attempt')))==16
  assert extract('incomplete')==''
  print('Verified prompts and duplicate protection in temporary storage')
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--run-approved-batch',action='store_true')
 args=parser.parse_args()
 plan=validated()
 if args.run_approved_batch:
  if any((root.parent/'research-524/outputs').glob('*')):raise ValueError('Original pilot started. Do not duplicate it.')
  from host import ask,setup
  execute(plan,ask,setup,root/'outputs')
 else:dry(plan)
