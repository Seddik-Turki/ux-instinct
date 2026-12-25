import json,importlib.util
from pathlib import Path
from generate import cases,prompt,sha
def load(p):
 spec=importlib.util.spec_from_file_location('r',p)
 r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r);return r
def parse(p):
 return [(q,s) for line in p.read_text(encoding='utf8').splitlines() if line.startswith('| ') and not line.startswith(('| Prompt','| Request')) for q,s in [[x.strip() for x in line.split('|')[1:3]]]]
def new(p):return [(q,s) for line in Path(p).read_text(encoding='utf-8-sig').splitlines() for s,q in [line.split('|',1)]]
def check():
 old=Path('../layered')
 if old.exists():
  import shutil
  Path('prior').mkdir(exist_ok=True)
  for name in ['route.py','library.json']:shutil.copyfile(old/'release/package'/name,Path('prior')/name)
  Path('previous.json').write_text(json.dumps(parse(old/'CHALLENGE.md')+parse(old/'HOLDOUT.md')))
 routers=[load(p+'/route.py') for p in ['prior','release/package']]
 sets={'Earlier regression prompts':json.loads(Path('previous.json').read_text()),'Additional requests':new('unseen.txt'),'Benchmark prompts':[(prompt(c),k) for k,c in cases.items()]}
 if Path('fresh.txt').exists():sets['Final diagnostic']=new('fresh.txt')
 out=['# Routing results','','Exact means the expected set without extra topics. Skip requires no injected text. All requests are authored examples, not production measurements. The older router only has 16 topics. Compare skips separately from coverage.','']
 for name,rows in sets.items():
  out+=['## '+name,'','| Request | Expected | Earlier | Current |','|---|---|---|---|']
  nums=[[0,0] for r in routers]
  counts=[0,0]
  for q,s in rows:
   want=set(s.split()) if s!='-' and (s!='skip' or name=='Benchmark prompts') else set()
   i=int(not want);counts[i]+=1
   a=[q.split('\n')[0],s]
   for j,r in enumerate(routers):
    ids,txt=r.select(q)
    ok=set(ids)==want and bool(txt)==bool(want)
    nums[j][i]+=int(ok)
    a.append((' '.join(ids) or ('core' if txt else 'skip'))+('' if ok else ' *'))
   out.append('| '+' | '.join(a)+' |')
   if a[-1].endswith('*'):print(a[0],a[-1])
  summary=f'{name} • UI exact, correct skips. Totals {counts}. Earlier {nums[0]}. Current {nums[1]}.'
  out+=['',summary,''];print(summary)
 Path('ACTIVATION.md').write_text('\n'.join(out),encoding='utf8')
if __name__=='__main__':check()

