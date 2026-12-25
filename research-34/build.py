from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'research-33'
release=root/'release'
archive=prev/'UX-Instinct-v2.11.2.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='3af862c8836388da7b8fdaf2f6eb7d193aadc5238003cfad24f0b45a1a36a93d'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
route=(release/'package/route.py').read_text(encoding='utf8')
anchor=" chat=r'chat|messag"
assert route.count(anchor)==1
route=route.replace(anchor,r""" if requested(r'proposed corrections?') and has(r'document|writing|manuscript|passage|text|editors?',text) and has(r'accept|reject',text):
  include('reviewedits')
 if scene and requested(r'parts (?:tree|hierarchy)'):
  include('selectiontree')
 if requested(r'(?:reviewer|copy ?editor|translator|editorial) suggestions?') and has(r'translations?|translator(?:[’\x27]s|s[’\x27])? desk|bilingual|writing|manuscript|copy ?desk|document|editing|editable|editors?',text):
  include('reviewedits')
 if has(r'forms?|sign[- ]?up|applications? (?:process|wizard)|registration wizard',text) and requested(r'saved (?:applications?|submissions? in progress)'):
  include('reentry')
"""+anchor)
route=route.replace('cad (?:viewer|viewport|workspace|assembly)',r'cad (?:viewer|viewport|workspace|assembly|browser(?= (?:with|showing|for) (?:a |an |the )?(?:linked )?(?:parts (?:tree|hierarchy)|assembly|models?)))')
route=route.replace(" if 'snapshots' in active:",r""" if scene and has(r'(?:no|without|disable|omit|exclude) (?:object |part )?picking',text):
  hits=[h for h in hits if h[3]!='picking']
 if has(r'(?:no|without|omit|exclude) (?:reviewer|translator|editorial) suggestions?',text) and not has(r'autocomplete|typeahead|combobox|(?:search|query|address|recipient|mention) suggestions?',text):
  hits=[h for h in hits if h[3]!='suggestions']
 if 'snapshots' in active:""")
for folder in ['package' ,'ux-instinct/scripts']:
 (release/folder/'route.py').write_text(route,encoding='utf8',newline='\n')
import examples
with (release/'test_contextual.py').open('a',encoding='utf8',newline='\n') as f:
 f.write("\nclass Transfer(unittest.TestCase):\n def test_domain_pairs(self):\n  for q,want,avoid in "+repr(examples.cases)+":\n   with self.subTest(q=q):\n    ids=route.select(q)[0]\n    self.assertTrue(set(want)<=set(ids),ids)\n    self.assertFalse(set(avoid).intersection(ids),ids)\n")
sys.path[:0]=[str(root.parent/"research-28"/k) for k in ['','context','focus','language']]
import probes,field_cases,unseen,guide_probe
guide_data=json.loads((root.parent/"research-28"/'language/guide-results.json').read_text(encoding='utf8'))


guide_data=guide_data['cases']
req=json.loads((release/'requests.json').read_text(encoding='utf8'))
m=probes.load(root)
results=dict(legacy=probes.score(m),field=field_cases.run(root),later=unseen.evaluate(root),guides=guide_probe.score(m,guide_data))
(root/'results.json').write_text(json.dumps(results,indent=2))
print('legacy',results['legacy']['errors'][:4])
for k in ['field','later','guides']:print(k,[i for i,r in enumerate(results[k]) if not r.get('passed',r.get('hit'))])
print('catalog',[(k,m.select(q)[0]) for k,q in req.items() if k not in m.select(q)[0]])


if '--package' not in sys.argv:raise SystemExit()
assert not results['legacy']['errors']
assert all(x.get('passed',x.get('hit')) for k in ['field','later','guides'] for x in results[k])

files={k:(release/k).read_bytes() for k in sorted(names)}
with tempfile.TemporaryDirectory() as tmp:
 archive=Path(tmp)/'UX-Instinct-v2.12.zip'
 with zipfile.ZipFile(archive,'w') as z:
  for k,b in files.items():z.writestr(zipfile.ZipInfo(k),b,compress_type=zipfile.ZIP_DEFLATED)
 target=Path(tmp)/'clean'
 with zipfile.ZipFile(archive) as z:z.extractall(target)
 assert all((target/k).read_bytes()==b for k,b in files.items())
 subprocess.run([sys.executable,'-m','unittest','discover'],cwd=target,check=True)
 payload=archive.read_bytes()
 (root/archive.name).write_bytes(payload)
 (root/'manifest.json').write_text(json.dumps(dict(archive=sha(payload),files={k:sha(v) for k,v in files.items()}),indent=2))
 print(sha(payload))


