from pathlib import Path
import json,sys,hashlib
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'release/package'))
import route
results={}
for src in ['cases','holdout']:
 rows=[]
 for expected,q in json.loads((root.parent/f'research-41/{src}.json').read_text()):
  ids,body=route.select(q)
  ok=(expected.lstrip('!') in ids)==(not expected.startswith('!'))
  assert ok and len(body)<=1450,(expected,ids,q)
  rows.append(dict(q=q,ids=ids,expected=expected))
 results[src]=rows
 print(src,len(rows))
for k,q in json.loads((root.parent/'research-38/briefs.json').read_text(encoding='utf8')).items():
 ids,body=route.select(q)
 assert 'Test startup and success' in body
 if k=='margin':assert 'Reopen both via UI' in body and 'older acknowledgement' in body
 if k=='beacon':assert 'at every width' in body and 'reply ID' in body
 print(k,len(body),ids)
 results[k]=dict(ids=ids,size=len(body))
for f in ['route.py','library.json']:
 assert (root/'release/package'/f).read_bytes()==(root/'release/ux-instinct/scripts'/f).read_bytes()
(root/'checked.json').write_text(json.dumps(results,indent=2))
