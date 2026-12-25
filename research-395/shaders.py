from shadercheck import *
import hashlib
seen=set();rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 p=b.new_page(offline=True,service_workers='block')
 p.evaluate("""()=>{window.gl1=document.createElement('canvas').getContext('webgl');window.gl2=document.createElement('canvas').getContext('webgl2')}""")
 for num in [382,388,390,392,394]:
  for f in sorted(Path('../research-'+str(num)+'/outputs').glob('*.html')):
   digest=hashlib.sha256(f.read_bytes()).hexdigest()
   if digest in seen:continue
   seen.add(digest)
   assert json.loads(f.with_suffix('.json').read_text())['output']==digest
   checks=compile_app(p,f)
   if checks:rows.append(dict(study=num,file=f.name,digest=digest,checks=checks))
 repaired=compile_app(p,Path('../research-392/diagnostic/show1-sol-control.html'))
 assert len(repaired)==2 and all(j['status']=='compiled' for j in repaired)
 b.close()
Path('shaders.json').write_text(json.dumps(rows,indent=2))
print(len(seen),len(rows),sum(len(v['checks']) for v in rows))
for v in rows:
 for j in v['checks']:
  if j['status']!='compiled':print(v['study'],v['file'],j)

