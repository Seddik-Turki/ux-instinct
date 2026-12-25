from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'research-30'
release=root/'release'
archive=prev/'UX-Instinct-v2.11.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='9240b92afca086e6b8c9211a09258860fa47e81d459d468870fde0e647e57ef4'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='framing':
  card['text']='Fit off-center bounds to usable viewport, aspect, projection and clipping. On phones check small parts after explosion. Use available space and retain precise list selection. Orbit around the intended pivot. Preserve target on orientation changes. Cancel stale easing on input. Return to overview with selection and geometry intact.'
 if card['id']=='reviewedits':
  card['text']='Track anchors through insertions and duplicate text. Flag lost targets. Apply only the chosen edit. Keep author and location. Return focus to edited text. Test Ctrl/Cmd+Z immediately after accept or reject, then redo. Restore text, anchor and proposal status together. Also type, undo typing, undo review. Offer contextual touch undo.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8',newline='\n') as f:
 f.write('''
### Undo before typing

An accept or reject button can disappear while focused. Put the caret back in the affected passage as part of the same action. Use an existing toolbar or edit menu for a reversible touch action. Keep the resting page unchanged. Check the shortcut immediately, without clicking the editor first. Then type and undo twice. Redo twice. Verify the other proposal and earlier text survive, including duplicate phrases. Switch documents and check history isolation. Keep shortcuts scoped to their owner.
''')
with (release/'test_commands.py').open('a',encoding='utf8',newline='\n') as f:
 f.write('''
class DecisionFocus(unittest.TestCase):
 def test_small_parts(self):
  ids,body=route.select('Build a 3D exploded view of a mechanical assembly with a parts tree and fullscreen.')
  for s in ('small parts','precise list selection','pivot','fullscreenchange'):
   self.assertIn(s,body)
  self.assertLessEqual(len(body),1450)
 def test_focus_before_followup(self):
  ids,body=route.select('Build a document editor with inline suggestions, accept and reject, and autosave.')
  for s in ('Return focus','immediately after accept or reject','contextual touch undo','undo typing, undo review'):
   self.assertIn(s,body)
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
 archive=Path(tmp)/'UX-Instinct-v2.11.1.zip'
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


