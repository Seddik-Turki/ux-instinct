from pathlib import Path
import json,hashlib,importlib.util,sys
for n in (sys.argv[1:] or ['160','168']):
 p=Path('../research-'+n+'/release/package/route.py')
 spec=importlib.util.spec_from_file_location('route',p)
 r=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(r)
 results=[]
 for i,line in enumerate(Path('cases.txt').read_text().splitlines(),1):
  q=line[2:]
  want=line[0]=='+'
  h=r.guidance(q,True)
  active='focused field' in h and 'sent message' in h
  ids=r.plan(q)[0]
  results.append(dict(i=i,prompt=q,want=want,active=active,topics=ids,keyboard='keyboard moves' in h,hint=h))
  if active!=want:print(n,i,ids)
 print(n,sum(t['active'] and t['want'] for t in results),sum(t['active'] and not t['want'] for t in results),sum(t['keyboard'] and t['want'] for t in results))
 Path('results-'+n+'.json').write_text(json.dumps(dict(router=hashlib.sha256(p.read_bytes()).hexdigest(),cases=results),indent=2))
