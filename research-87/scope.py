from pathlib import Path
import json,sys
sys.path.insert(0,'../research-86/release/package')
import route
rows=[]
for key in ['68/cases','68/fresh','69/holdout','70/transfer','70/unseen','75/cases','75/unseen','75/fresh','79/fresh','79/holdout','81/fresh','81/holdout']:
 n,f=key.split('/')
 for q,*_ in json.loads(Path(f'../research-{n}/{f}.json').read_text(encoding='utf8')):
  if route.guidance(q,True)!=route.deferred(q):
   ids,body=route.select(q)
   rows.append(dict(prompt=q,ids=ids,detail=body,hint=route.guidance(q,True)))
   print(len(rows),q[:90])
Path('scope.json').write_text(json.dumps(rows,indent=2))
