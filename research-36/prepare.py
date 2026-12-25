from pathlib import Path
s=Path('../research-34/build.py').read_text(encoding='utf8')
s=s.replace("prev=root.parent/'research-33'","prev=root.parent/'research-34'").replace("archive=prev/'UX-Instinct-v2.11.2.zip'","archive=prev/'UX-Instinct-v2.12.zip'").replace('3af862c8836388da7b8fdaf2f6eb7d193aadc5238003cfad24f0b45a1a36a93d','e3ac2e2ce98b0e83f33a021eee6f921a850b52fd4d95839788a14933a0c23413').replace("archive=Path(tmp)/'UX-Instinct-v2.12.zip'","archive=Path(tmp)/'UX-Instinct-v2.12.1.zip'")
s=s[:s.index('route=')]+"""for card in a:
 if card['id']=='selectiontree':
  card['text']='Link stable object IDs. Pick either way to mark row and geometry itself. Give the visible silhouette a contrasting outline through orbit. Use exact unblended IDs, never antialiased face colors. Outline only ID boundaries. Clear on hide. Keep focus, materials and multiselect. Reveal ancestors. Expansion never selects.'
 if card['id']=='picking':
  card['text']='Pick frontmost eligible geometry after resize. Respect locks. Use rays or integer scanline IDs in draw order. Capture drag. Clear on cancel, lost capture or blur. Ignore clicks after drag. Box matches preview both ways. Cancel restores.'
 if card['id']=='framing':
  card['text']='Fit off-center bounds to viewport, aspect, projection and clipping. Check small parts after explosion on phones. Keep precise list selection. Orbit about intended pivot. Preserve target on reorientation. Stop easing on input. Return to overview with selection and geometry intact.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\\\\n',encoding='utf8',newline='\\\\n')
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
""".replace('\\\\n','\\n')+s[s.index('sys.path[:0]'):]
Path('build.py').write_text(s,encoding='utf8')
