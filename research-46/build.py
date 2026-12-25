from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'research-45'
release=root/'release'
archive=prev/'UX-Instinct-v2.13.4.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='996dfc25af336708a0b9fee74d6b94790ddc3337d840e83a5aeb141fc874033f'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for folder in ('package','ux-instinct/scripts'):
 path=release/folder/'route.py'
 route_text=path.read_text(encoding='utf8')
 start=route_text.index(' other_editor=')
 end=route_text.index(" if has(r'(?:edit|change|remove|delete|correct) (?:a |the )?message",start)
 route_text=route_text[:start]+(root/'scope.txt').read_text(encoding='utf8')+route_text[end:]
 route_text=route_text.replace('authors?|editors?|reviewers?|users?', 'authors?|editors?|reviewers?|users?|(?:the )?translator')
 route_text=route_text.replace("PROSE+r'|editor|documents?|legal drafting'","PROSE+r'|editor|documents?|legal drafting|bilingual|translation|translator'")
 route_text=route_text.replace("and not has(r'autocomplete|typeahead|combobox|(?:search|query|address|recipient|mention) suggestions?',text):","and not completion:")
 route_text=route_text.replace("revisions+r'[.!?] (?:authors?", "revisions+r'(?: [^.;!?]{1,28})?[.!?] (?:authors?")
 path.write_text(route_text,encoding='utf8',newline='\n')
with (release/'test_commands.py').open('a',encoding='utf8') as f:
 f.write("\nclass InputAndReview(unittest.TestCase):\n def test_proposals(self):\n  for q,review,completion in "+repr(json.loads((root/'cases.json').read_text()))+":\n   ids,t=route.select(q)\n   self.assertEqual('reviewedits' in ids,review,q)\n   if completion is not None:self.assertEqual('suggestions' in ids,completion,q)\n   self.assertLessEqual(len(t),1450)\n")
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
 archive=Path(tmp)/'UX-Instinct-v2.13.5.zip'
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


