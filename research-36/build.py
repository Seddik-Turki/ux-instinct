from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'research-34'
release=root/'release'
archive=prev/'UX-Instinct-v2.12.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='e3ac2e2ce98b0e83f33a021eee6f921a850b52fd4d95839788a14933a0c23413'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='selectiontree':
  card['text']='Link stable object IDs. Pick either way to mark row and geometry itself. Give the visible silhouette a contrasting outline through orbit. Use exact unblended IDs, never antialiased face colors. Outline only ID boundaries. Clear on hide. Keep focus, materials and multiselect. Reveal ancestors. Expansion never selects.'
 if card['id']=='picking':
  card['text']='Pick frontmost eligible geometry after resize. Respect locks. Use rays or integer scanline IDs in draw order. Capture drag. Clear on cancel, lost capture or blur. Ignore clicks after drag. Box matches preview both ways. Cancel restores.'
 if card['id']=='framing':
  card['text']='Fit off-center bounds to viewport, aspect, projection and clipping. Check small parts after explosion on phones. Keep precise list selection. Orbit about intended pivot. Preserve target on reorientation. Stop easing on input. Return to overview with selection and geometry intact.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8') as f:
 f.write('''
### Inspect dense assemblies

A shaded pixel can combine colors from several faces. Keep part ownership discrete. With a scene graph, raycast current visible geometry and map each hit back to its part. In a software canvas renderer, fill a separate integer array at pixel centers using the same projection and draw order. Sample that array in its own coordinates, including after a resize. Compare neighboring owners to outline the visible selected region. Internal edges between faces of one part must stay invisible. Test five separated taps inside a thin component, then orbit and resize. Check both the object and the tree row.
''')
with (release/'test_commands.py').open('a',encoding='utf8') as f:
 f.write('''
class Mask(unittest.TestCase):
 def test_dense_scene(self):
  ids,body=route.select('Build a 3D exploded assembly viewer with a parts tree, fullscreen and orbit controls.')
  for signal in ('integer scanline IDs','unblended IDs','silhouette','fullscreenchange','pivot'):
   self.assertIn(signal,body)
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
 archive=Path(tmp)/'UX-Instinct-v2.12.1.zip'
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


