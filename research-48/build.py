from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'research-47'
release=root/'release'
archive=prev/'UX-Instinct-v2.13.6.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='9884432b034ac6f87008f5078e6841dd0da989de4c6119dee4bf6af2449c28d5'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='edits':
  card['text']='Keep non-secret edits per record. Under a shared lock reread and compare base revision. Merge disjoint edits or save a conflict copy. Keep other records and new typing on failure. Edit two tabs before autosave. Reopen both via UI. Preview without saving. Test zero idle writes.'
for folder in ('package','ux-instinct/scripts'):
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+chr(10),encoding='utf8',newline=chr(10))
 path=release/folder/'route.py'
 route_text=path.read_text(encoding='utf8')
 route_text=route_text.replace("documentation|transcript',text)",r"documentation|transcript(?! editor\b)',text)")
 route_text=route_text.replace("PROSE=r'manuscripts?", "PROSE=r'thes(?:is|es)|dissertations?|books?|transcripts?|manuscripts?")
 route_text=route_text.replace(' nontext=scene or has(', " nontext=scene or has(r'cad|geometry|floor planner|furniture positions?|object placement',text) or has(")
 path.write_text(route_text,encoding='utf8',newline='\n')
p=release/'ux-instinct/SKILL.md'
p.write_text(p.read_text(encoding='utf8').replace("Verify its contents.","Read it, then reopen the original. Viewing a copy must leave the original unchanged. Require an explicit restore action to replace it."),encoding='utf8',newline=chr(10))
with (release/'ux-instinct/references/continuity.md').open('a',encoding='utf8') as f:
 f.write('''
### A preview is not a restore action

Change the same sentence differently in two tabs. Save in either order. Close both. Record which text the primary document opens with. Open the competing version from the app and inspect its text. Close without editing and open the primary document again. Verify that viewing history did not replace the primary text or create another version. Test restoring separately and offer a route back to the pre-restore state.
''')
with (release/'test_commands.py').open('a',encoding='utf8') as f:
 f.write("\nclass RecoveryInspection(unittest.TestCase):\n def test_copy(self):\n  _,body=route.select('Build an editor for essays with autosave.')\n  self.assertIn('Preview without saving',body)\n def test_proposals(self):\n  for q,review,completion in "+repr(json.loads((root/'cases.json').read_text()))+":\n   ids,t=route.select(q)\n   self.assertEqual('reviewedits' in ids,review,q)\n   if completion is not None:self.assertEqual('suggestions' in ids,completion,q)\n   self.assertLessEqual(len(t),1450)\n")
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
 archive=Path(tmp)/'UX-Instinct-v2.13.7.zip'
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


