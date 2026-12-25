"""Independent headings with a uniform build instruction. Standardized app context is added."""
from pathlib import Path
import re,gzip,json,hashlib,sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent))
import probes
cases={
 'team chat':[(164,'forwarding'),(168,'readstate'),(173,'--thread'),(175,'outcome'),(176,'search'),(178,'--files'),(204,'correction'),(207,'correction')],
 'document editor':[(73,'historyscope'),(74,'versions'),(75,'reviewedits'),(182,'versions')],
 'writing workspace':[(183,'versions'),(184,'reentry')],
 '3D viewer':[(14,'picking'),(22,'framing'),(36,'picking'),(39,'framing'),(43,'framing'),(44,'framing'),(187,'picking'),(189,'manipulation'),(192,'picking'),(193,'manipulation')]
}
def compile_rows():
 guides=json.loads((root/'guide-index.local.json').read_text())
 rows=[]
 for base,tests in cases.items():
  for i,key in tests:
   x=guides[i]
   with gzip.open(root.parent.parent/'collection/raw'/x['family']/x['file']) as g:line=next(l for j,l in enumerate(g) if j==x['row'])
   assert hashlib.sha256(line).hexdigest()==x['digest']
   r=json.loads(line)
   title=next(l for l in r['text'].splitlines() if re.match(r'^# |^title:|^\s*<h1>|^## ',l))
   title=re.sub(r'^(?:title:|#+)\s*|<[^>]+>|\{%.*?%\}','',title.strip()).strip(" '\"")
   if title.startswith('Std '):title=re.sub(r'(?<=[a-z])(?=[A-Z])',' ',title[4:])
   q='Add '+title.lower()+' to the '+base+'.'
   rows.append(dict(id=i,expected=key,prompt=q,context=base,source=x))
 return rows
def score(router,rows):
 out=[]
 for row in rows:
  ids,body,scene,details=router.plan(row['prompt'])
  out.append(dict(id=row['id'],ids=ids,flags=details,hit=row['expected'] in ids+details,chars=len(body)))
 return out
if __name__=='__main__':
 rows=compile_rows()
 data=dict(cases=rows)
 for version,folder in [('2.8.2','focus'),('2.9','context'),('2.9.1','language')]:
  m=probes.load(root.parent/folder)
  results=data[version]=score(m,rows)
  print(version,sum(r['hit'] for r in results),len(results))
 for x,r in zip(rows,results):
  if not r['hit']:print(x['id'],x['prompt'],r['ids'])
 (root/'guide-results.json').write_text(json.dumps(data,indent=2))
