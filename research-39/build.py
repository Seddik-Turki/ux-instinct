from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'research-38'
release=root/'release'
archive=prev/'UX-Instinct-v2.12.2.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='201e7d9d07f24e64cc9bc01dcc934069bc861ecce3f98bda33ca4c8d8d1b0449'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
cards=json.loads((root/'candidate.json').read_text(encoding='utf8'))
for card in a:
 if card['id'] in cards:card['text']=cards[card['id']]
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
with (release/'ux-instinct/references/continuity.md').open('a',encoding='utf8') as f:
 f.write('''
### Preserve established keyboard behavior

Use the existing composer setting, visible hint and handler. Check the same keys before and after narrowing the window. If Enter creates a line and Ctrl or Cmd plus Enter sends, retain both paths. Simulate a composing keystroke and a 229 event. Verify that neither sends. Avoid adding preferences or reminders to the resting design.

### Competing saves

Open the same record twice. Type at opposite ends before either autosave finishes. Repeat in reverse order. Close both and reopen. Check that both edits survive. Repeat with competing replacements of the same word. Within a transaction or shared lock compare the saved revision to the edit base. Preserve incompatible work as an accessible recovered copy or let the user resolve it before closing. Avoid guessing when anchors or rich text ranges are ambiguous. A warning alone cannot recover the text. A failed write must leave an editable draft and an honest save state. Retry without duplicating the copy.
''')
with (release/'test_commands.py').open('a',encoding='utf8') as f:
 f.write('''
class Preservation(unittest.TestCase):
 def test_binding(self):
  ids,t=route.select("Build a production messenger with channels, message replies, an outbox and a compact rundown.")
  for signal in ('configured keys','at every width','original room','reply ID','229','operation ID','draft revision'):
   self.assertIn(signal,t)
  self.assertLessEqual(len(t),1450)
 def test_competing(self):
  ids,t=route.select("Build an editing desk for three cookbook recipes with editable method text, reviewer suggestions with accept and reject, and autosave.")
  for signal in ('base revision','conflict copy','two tabs','zero idle writes','proposal status','older acknowledgement','independent history'):
   self.assertIn(signal,t)
  self.assertLessEqual(len(t),1450)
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
 archive=Path(tmp)/'UX-Instinct-v2.13.0.zip'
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


