from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'idle'
release=root/'release'
archive=prev/'UX-Instinct-v2.10.4.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='421186508b3c15010b18d303ee76f01ea542c9b7e2c9281a38dc70c912b9229e'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='snapshots':
  card['text']='Show which document and revision a snapshot contains. Preview and cancel preserve edits. If restoring a copy, distinguish it in the existing list even for identical titles and timestamps. Reopen both by ID after switching away. Verify contents. State actual retention limits.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
### Find the restored work again

Recover a copy twice within one displayed minute. Return from another notebook. Can someone choose the correct copy before opening it? Use the existing list label or metadata to distinguish the original, recovered copy and subsequent copies. Include a consistent accessible name. Keep the underlying title intact when the product treats it as user content. Distinguish items by stable identity in storage. Avoid a new panel or permanent instructions. Verify the recovered text, the original unsaved wording, and any same-title note in another notebook separately.
""")
with (release/'INSTALL.md').open('a',encoding='utf8',newline='\n') as f:
 f.write('\nVersion 2.10.5 strengthens recovery checks for duplicate list labels and matching timestamps.\n')
with (release/'test_commands.py').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
class CopyLabels(unittest.TestCase):
 def test_duplicate(self):
  q='Build a notebook editor with file recovery from snapshots and sync history'
  ids,body=route.select(q)
  for phrase in ('identical titles and timestamps','zero idle writes','Reopen both by ID'):
   self.assertIn(phrase,body)
   self.assertNotIn(phrase,route.deferred(q))
  self.assertLessEqual(len(body),1450)
""")

sys.path[:0]=[str(root.parent/k) for k in ['','context','focus','language']]
import probes,field_cases,unseen,guide_probe
guide_data=json.loads((root.parent/'language/guide-results.json').read_text(encoding='utf8'))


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
 archive=Path(tmp)/'UX-Instinct-v2.10.5.zip'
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


