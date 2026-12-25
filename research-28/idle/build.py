from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'writes'
release=root/'release'
archive=prev/'UX-Instinct-v2.10.3.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='52d9999357d67ce837fb6fed53268be716b87202340f69c26e02e36ec9b50e16'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='versions':
  card['text']='Compare local, base and saved revisions. Serialize read-merge-write via transaction or shared lock. Patch only dirty IDs. Preserve both conflicting edits. Remote events refresh without saving back. Keep tab selection local. Verify zero idle writes after overlap. Cancel safely. Keep recovery until durably saved. Check reopening. Keep controls usable during warnings.'
 if card['id']=='edits':
  card['text']='Keep non-secret edits per record. Serialize read-merge-write via transaction or shared lock by revision. Preserve other records and newer typing through failure. Never echo storage events into saves. Reopen both changes. Check zero idle writes.'
 if card['id']=='dispatch':
  card['text']='Separate scheduled and sent. Show room, time and zone. Reschedule or cancel by ID. Recheck permissions and delivery races. No closed-tab timer claims. Serialize shared read-change-write via transaction or shared lock. Patch only dirty IDs. Never echo remote writes. Stale drafts must not erase jobs or revive canceled ones.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
### After the last edit

Open different notes in two views. Commit one edit, allow pending work to finish, then count writes while idle. Expect none from these views. Never call save unconditionally from a storage or sync notification. Refresh clean records, preserve dirty input, and reconcile against its actual base. Keep active selection, scrolling and focus local to each view. A preference for where to resume can be stored separately. Confirm neither tab jumps when the other changes records. A lock alone can serialize a feedback loop indefinitely.
""")
with (release/'INSTALL.md').open('a',encoding='utf8',newline='\n') as f:
 f.write('\nVersion 2.10.4 checks idle writes and tab-local navigation after concurrent editing.\n')
with (release/'test_commands.py').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
class QuietAfterEdit(unittest.TestCase):
 def test_quiet(self):
  for q in ['Build a team document editor with version history','Create an editor with file recovery from snapshots and sync history','Build a notebook that saves as you type']:
   ids,body=route.select(q)
   self.assertIn('zero idle writes',body)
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
 archive=Path(tmp)/'UX-Instinct-v2.10.4.zip'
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


