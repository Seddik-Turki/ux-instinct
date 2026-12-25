from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'research-31'
release=root/'release'
archive=prev/'UX-Instinct-v2.11.1.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='33e3f6c5e81838276fd9e5814d3932a5d1991c02aacbd554e763eaa36b084fa9'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='reviewedits':
  card['text']='Track anchors through duplicate text. Flag lost targets. After autosave resolve by document and proposal ID. Keep author and location. Return focus. Test Ctrl/Cmd+Z immediately after accept or reject, then redo. Restore text, anchor and proposal status together. Type, undo typing, undo review. Offer contextual touch undo.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8',newline='\n') as f:
 f.write('''
### Accept after a save

A save can replace document objects while a visible button still references the old proposal. Resolve its stable ID within the original document at action time. Recheck the current range, version and expected text. Stop on conflict. Commit text and proposal status atomically. Try prefixing the passage with a duplicate phrase. Accept once before autosave and once after it on fresh copies. Check that the intended occurrence alone changes, the right proposal closes and reload agrees. Repeat with rejection and keyboard undo.
''')
with (release/'test_commands.py').open('a',encoding='utf8',newline='\n') as f:
 f.write('''
class SavedProposal(unittest.TestCase):
 def test_resolution(self):
  ids,body=route.select('Build a document editor with inline suggestions, accept and reject, and autosave.')
  self.assertIn('After autosave resolve by document and proposal ID',body)
  self.assertIn('proposal status',body)
  self.assertLessEqual(len(body),1450)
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
 archive=Path(tmp)/'UX-Instinct-v2.11.2.zip'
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


