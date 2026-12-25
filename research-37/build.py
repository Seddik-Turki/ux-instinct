from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'research-36'
release=root/'release'
archive=prev/'UX-Instinct-v2.12.1.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='6d1dbba1699ff44ad259f472143dfb6cb23bb0e40764b5deecaf501bae93e8ad'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
for card in a:
 if card['id']=='picking':
  card['text']='Pick frontmost eligible geometry after resize. Respect locks. Use rays or integer scanline IDs in draw order. Preserve display DPR. Map CSS taps to mask scale. Capture drag. Clear on cancel, lost capture or blur. Ignore clicks after drag. Box matches preview both ways. Cancel restores.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8') as f:
 f.write('''
### Preserve display resolution

Keep the visible color buffer at its original device pixel ratio, including after fullscreen, resize and display changes. A separate ownership mask may use CSS resolution. Convert offsets from the current canvas rectangle to the actual mask width and height before sampling. Scale an overlay into the same displayed coordinates. Test density 1 and 2. Compare initial sharpness, taps near edges and the visible silhouette.
''')
with (release/'test_commands.py').open('a',encoding='utf8') as f:
 f.write('''
class Density(unittest.TestCase):
 def test_high_density(self):
  ids,body=route.select('Build a 3D exploded assembly viewer with a parts tree, fullscreen and orbit controls.')
  for signal in ('integer scanline IDs','unblended IDs','silhouette','fullscreenchange','pivot','display DPR','mask scale'):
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
 archive=Path(tmp)/'UX-Instinct-v2.12.2.zip'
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


