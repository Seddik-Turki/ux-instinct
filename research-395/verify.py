from preflight import *
import hashlib,tempfile
fixtures=[
 ('<script>throw new Error("must not execute");</script>',[]),
 ('<script>const edge=1;const edge=2;</script>',['syntax']),
 ('<svg><symbol id="note"></symbol></svg><section id="note"></section>',['duplicate-id']),
 ('<script>function draw(){}\nfunction draw(){}</script>',['review-function']),
 ('<template><div id="test"></div></template><div id="test"></div>',[]),
 ('<script type="application/json">{"note":false}</script>',[])]
with tempfile.TemporaryDirectory() as td:
 for i,(s,expected) in enumerate(fixtures):
  f=Path(td)/'index.html';f.write_text(s,encoding='utf8')
  assert [v['kind'] for v in scan(f)['flags']]==expected,i
seen=set();results=[]
for num in [382,388,390,392,394]:
 d=Path('../research-'+str(num))
 for f in sorted((d/'outputs').glob('*.html')):
  digest=hashlib.sha256(f.read_bytes()).hexdigest()
  if digest in seen:continue
  seen.add(digest)
  assert json.loads(f.with_suffix('.json').read_text())['output']==digest
  a=scan(f)
  results.append(dict(study=num,digest=digest,**a))
  if a['flags']:print(num,f.stem,a['flags'])
for num,path,kind in [(388,'icon-test/show1-astra-nudge.html','duplicate-id'),(390,'post-test/show1-sol-nudge.html','review-function'),(392,'diagnostic/show2-astra-nudge.html','syntax')]:
 d=Path('../research-'+str(num))
 f=d/path
 orig=scan(d/'outputs'/f.name)
 target={388:'chat',390:'post',392:"Identifier 'bottom' has already been declared"}[num]
 def present(a):return any(x['kind']==kind and x['name']==target for x in a['flags'])
 assert present(orig) and not present(scan(f))
Path('findings.json').write_text(json.dumps(results,indent=2))
print('Verified',len(fixtures),'fixtures, 3 isolated repairs,',len(results),'unique builds')
