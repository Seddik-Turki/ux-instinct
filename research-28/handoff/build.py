from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'labels'
release=root/'release'
archive=prev/'UX-Instinct-v2.10.5.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='e10ec35c95f34f9ae6aebf0716c0f0d86a3d252ae3b5724f243f0050477b3499'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='chat':
  card['text']='Keep drafts per conversation. Capture room, draft revision and payload on send. After success clear only that revision in its original room, even after switching away. Keep newer typing and failed drafts. Ignore stale loads. Enter sends nonblank text, Shift+Enter inserts a line. Respect IME including 229.'
 if card['id']=='selectiontree':
  card['text']='Link by stable object IDs. Picking either way marks row and geometry itself. Give the visible silhouette a contrasting outline that tracks orbit. Avoid faint tint and internal mesh edges. Clear on hide. Keep materials, focus and multi-select. Reveal linked ancestors. Expanding never selects.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
### Return to the sender

Hold a send pending. Move to another room and type there. Resolve the send and reopen both rooms from durable storage. The original message appears once in its destination. Its composer must no longer offer the sent draft. Keep the other roomâ€™s work. Repeat with a new draft in the original room that contains the very same text as the first. Matching text alone cannot identify the sent revision. A failed operation keeps the retryable payload separate from newer typing. Do not mark a queued operation delivered before confirmation.

### Read a selected part at a glance

At two camera angles, judge the scene with the tree out of sight. A small hue shift may blend into a similarly colored material. Use the rendererâ€™s selection pass or a contour of the visible selected region. Do not draw through other objects unless the product calls for it. Preserve the resting view. A color difference measurement can locate the change, but does not prove a user can identify it.
""")
with (release/'INSTALL.md').open('a',encoding='utf8',newline='\n') as f:
 f.write('\nVersion 2.10.6 checks draft identity on return and visible selection contrast.\n')
with (release/'test_commands.py').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
class ReturnAfterSend(unittest.TestCase):
 def test_origin(self):
  for prompt in ['Build a team messenger with scheduled messages and message search','Create a chat with offline sending and attachments']:
   ids,body=route.select(prompt)
   self.assertIn('original room',body)
   self.assertIn('draft revision',body)
   self.assertLessEqual(len(body),1450)
 def test_contrast(self):
  ids,body=route.select('Build a 3D scene viewer with scene tree, picking and Fit All')
  self.assertIn('contrasting outline',body)
  self.assertNotIn('contrasting outline',route.select('Build a chat with a tree of replies')[1])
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
 archive=Path(tmp)/'UX-Instinct-v2.10.6.zip'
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


