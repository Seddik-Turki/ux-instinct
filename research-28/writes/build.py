from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'saves'
release=root/'release'
archive=prev/'UX-Instinct-v2.10.2.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='85a33e85fff8c6e80fed13d79b23ada83f339b2b4d14c6b7e4cb3de8877a6bee'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='dispatch':
  card['text']='Separate scheduled and sent. Show room, time and zone. Reschedule or cancel by ID. Recheck permissions and delivery races. Never imply closed-tab timers work. Serialize every shared read-change-write across tabs, including drafts, via transaction or shared lock. Patch latest by ID. Stale sends must neither erase new jobs nor revive canceled ones.'
 if card['id']=='versions':
  card['text']='Compare local, base and saved revisions. Serialize the entire read-merge-write across tabs via transaction or shared lock. Patch only changed IDs. Keep both conflicting edits. Cancel without loss. Keep recovery until durably saved. Test overlapping saves through reopening. Leave controls usable during a warning.'
 if card['id']=='edits':
  card['text']='Keep non-secret edits per record. Guard writes by ID and revision. Serialize shared read-merge-write across tabs via transaction or shared lock. Preserve other records, conflicts and newer typing through failure or retry. Reopen and verify.'
 if card['id']=='selectiontree':
  card['text']='Link by stable object IDs. Picking from either side visibly marks row and object. Prefer a clear silhouette following orbit, not internal mesh edges. Clear on hide. Keep materials, focus and multi-select. Reveal ancestors when linked. Expanding alone never selects. Check the geometry itself.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
### Overlapping edits

Two tabs reading the latest value can both read the same revision. Test an intervening write immediately before commit. A third view should reopen both independent changes. When a shared store supports transactions or conditional updates, apply the change inside that boundary and handle a rejected revision. When coordinating browser tabs with a named lock, use one name for all writers of the shared store and read inside the lock. That only coordinates cooperating clients. Capture the intended record and edit at input time. Once queued, the user may switch documents. Keep newer typing and preserve unsaved work if coordination fails. Never report a successful save just because it entered a queue.

For tree selection, inspect a smooth rounded form and a faceted one against light and dark backgrounds. An edge drawn around every triangle can change how the material reads. Check that an active cue distinguishes both shapes while leaving the resting view alone.
""")
with (release/'INSTALL.md').open('a',encoding='utf8',newline='\n') as f:
 f.write('\nVersion 2.10.3 tests overlapping saves and selection on dense geometry.\n')
with (release/'test_commands.py').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
class Overlap(unittest.TestCase):
 def test_shared(self):
  for q in ['Build an editor with autosave','Build a messenger with scheduled messages and message search','Create a writing app with file recovery from snapshots and sync history']:
   ids,body=route.select(q)
   self.assertIn('shared lock',body)
   self.assertLessEqual(len(body),1450)
   self.assertNotIn('shared lock',route.deferred(q))
 def test_visible(self):
  ids,body=route.select('Build a 3D viewer with a scene tree and Fit All.')
  self.assertIn('silhouette',body)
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
 archive=Path(tmp)/'UX-Instinct-v2.10.3.zip'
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

