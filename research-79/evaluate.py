import json,importlib.util,shlex
from pathlib import Path
root=Path(__file__).resolve().parent
def route(path):
 spec=importlib.util.spec_from_file_location('router',path/'route.py')
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
def assess(folder,tests):
 r=route(root/folder/'package')
 alt=route(root/folder/'ux-instinct/scripts')
 rows=[]
 for i,(q,yes,no) in enumerate(tests):
  ids,body=r.select(q)
  assert (ids,body)==alt.select(q)
  hint=r.deferred(q)
  assert hint==alt.deferred(q) and len(body)<=1450 and len(ids)<=4
  if ids:
   args=shlex.split(hint.split(chr(96))[1])[3:]
   assert (ids,body)==r.render([a for a in args if not a.startswith('--')],'--scene' in args,detail=args)
   assert len(hint)<600 and q not in hint
  ok=set(yes.split())<=set(ids) and not set(no.split()).intersection(ids)
  rows.append(dict(prompt=q,ids=ids,checks=body if ids else '',hint=hint,ok=ok))
  if not ok:print(i+1,ids,q[:55])
 print(folder,sum(r['ok'] for r in rows),'/',len(rows))
 return rows
if __name__=='__main__':
 tests=json.loads((root/'cases.json').read_text(encoding='utf8'))
 data={k:assess(k,tests) for k in ('baseline','release') if (root/k).exists()}
 (root/'comparison.json').write_text(json.dumps(data,indent=2))
