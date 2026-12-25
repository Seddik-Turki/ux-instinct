from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'research-41'
release=root/'release'
archive=prev/'UX-Instinct-v2.13.1.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='5c04fdf6780232391389e7757c8e588e43f779a13a311623a2c10dede1a561c1'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='edits':
  card['text']='Keep non-secret edits per record. Under a shared lock reread and compare base revision. Merge disjoint edits or save a conflict copy. Keep other records and newer typing on failure. Never echo saves. Edit in two tabs before autosave. Reopen both via UI. Check zero idle writes.'
for folder in ('package','ux-instinct/scripts'):
 path=release/folder/'route.py'
 route_text=path.read_text(encoding='utf8')
 route_text=route_text.replace('Check success first. Simulate failures only in tests, never in the default flow.','Test startup and success. Simulate failures only in tests, never on launch.')
 route_text=route_text.replace('two.person|conversation|send|private|team|composer|threaded','two.person|conversation|send|private|team|staff|composer|threaded')
 route_text=route_text.replace(" if has(r'writing (?:workspace|app)|notebook|editor|journal|composer|word processor|document|manuscript',text) and requested(", " if not has(r'(?:report|chart|graph|dashboard) (?:about|on|of|showing) (?:how often|how frequently|the frequency)',text) and has(r'writing (?:workspace|app)|notebook|editor|journal|composer|word processor|document|manuscript',text) and requested(")
 path.write_text(route_text,encoding='utf8',newline='\n')
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
p=release/'ux-instinct/SKILL.md'
p.write_text(p.read_text(encoding='utf8').replace('Verify the ordinary success path first.', 'Load the final artifact in a clean browser when available. Check startup errors and perform the primary action. Repeat after the last change. If the app stores a recovery copy, close all tabs and open that copy through normal navigation. Verify its contents.'),encoding='utf8',newline='\n')
with (release/'test_commands.py').open('a',encoding='utf8') as f:
 f.write('''
class Recoverability(unittest.TestCase):
 def test_reopen(self):
  ids,body=route.select('Build a writing workspace that saves while I type.')
  for part in ('shared lock','conflict copy','Reopen both via UI','Test startup and success'):self.assertIn(part,body)
 def test_staff(self):
  self.assertIn('chat',route.select('Create a staff DM window for event organizers')[0])
  self.assertNotIn('edits',route.select('Build a report on how often the editor saves notes while I type.')[0])
''')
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
 archive=Path(tmp)/'UX-Instinct-v2.13.2.zip'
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


