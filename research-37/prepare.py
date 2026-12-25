from pathlib import Path
old=Path('../research-36')
s=(old/'build.py').read_text(encoding='utf8').replace("prev=root.parent/'research-34'","prev=root.parent/'research-36'").replace("archive=prev/'UX-Instinct-v2.12.zip'","archive=prev/'UX-Instinct-v2.12.1.zip'").replace('e3ac2e2ce98b0e83f33a021eee6f921a850b52fd4d95839788a14933a0c23413','6d1dbba1699ff44ad259f472143dfb6cb23bb0e40764b5deecaf501bae93e8ad').replace("archive=Path(tmp)/'UX-Instinct-v2.12.1.zip'","archive=Path(tmp)/'UX-Instinct-v2.12.2.zip'")
s=s[:s.index(" if card['id']=='selectiontree'")]+""" if card['id']=='picking':
  card['text']='Pick frontmost eligible geometry after resize. Respect locks. Use rays or integer scanline IDs in draw order. Preserve display DPR. Map CSS taps to mask scale. Capture drag. Clear on cancel, lost capture or blur. Ignore clicks after drag. Box matches preview both ways. Cancel restores.'
"""+s[s.index('for folder in'):]
s=s[:s.index('### Inspect')]+"""### Preserve display resolution

Keep the visible color buffer at its original device pixel ratio, including after fullscreen, resize and display changes. A separate ownership mask may use CSS resolution. Convert offsets from the current canvas rectangle to the actual mask width and height before sampling. Scale an overlay into the same displayed coordinates. Test density 1 and 2. Compare initial sharpness, taps near edges and the visible silhouette.
"""+s[s.index("''')\nwith (release/'test_commands"):]
s=s[:s.index('class Mask')]+"""class Density(unittest.TestCase):
 def test_high_density(self):
  ids,body=route.select('Build a 3D exploded assembly viewer with a parts tree, fullscreen and orbit controls.')
  for signal in ('integer scanline IDs','unblended IDs','silhouette','fullscreenchange','pivot','display DPR','mask scale'):
   self.assertIn(signal,body)
  self.assertLessEqual(len(body),1450)
"""+s[s.index("''')\nsys.path[:0]"):]
Path('build.py').write_text(s,encoding='utf8')
