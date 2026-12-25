from pathlib import Path
import json,sys,importlib.util
root=Path(__file__).resolve().parent
def module(n):
 base=root.parent/('research-'+str(n))/'release/package'
 spec=importlib.util.spec_from_file_location('candidate'+str(n),base/'route.py')
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
trials=json.loads((root/'external.json').read_text(encoding='utf8'))
obs={}
for n in (42,45,46,47):
 m=module(n)
 results=[]
 for i,(q,r,c) in enumerate(trials):
  ids,t=m.select(q)
  assert len(t)<=1450
  passed=(('reviewedits' in ids)==r and ('suggestions' in ids)==c)
  results.append(dict(index=i+1,passed=passed,topics=ids,length=len(t)))
 print(n,len([x for x in results if x['passed']]),[(x['index'],x['topics']) for x in results if not x['passed']])
 obs[n]=results
(root/'bench.json').write_text(json.dumps(obs,indent=2))
