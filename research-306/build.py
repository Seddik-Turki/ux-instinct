from pathlib import Path
import zipfile,hashlib
base=Path('../research-301')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='00afa25019605597e1156eb6f45f8be62c49f2e277930aea6577c9d0b4399482'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.70 candidate',b'2.17.71 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py','test_named_layout.py','test_spatial.py']:
 for a,b in [(b'Check phone, split pane and desktop widths.',b'Check phone, split pane and desktop.'),(b'Try clear spots off objects before hiding.',b'Try spots off objects before hiding.'),(b'Test render and picking.',b'Test render and picking at 568x320.')]:
  assert data[k].count(a)==1,(k,a)
  data[k]=data[k].replace(a,b)
k='ux-instinct/references/continuity.md'
a=b'Verify actual geometry is visible before scoring input.'
assert data[k].count(a)==1
data[k]=data[k].replace(a,b'At 568 by 320 and a second short landscape size, try selecting the middle of each visible object. Check which element actually receives the click. A camera strip can intercept a visible target. Reflow existing controls into free space, then resize the canvas and update picking together. With an object focused, press Right and check only that object moves. Repeat after orbiting.\n\n'+a)
data['test_scene_target.py']+=b"""
 def test_short_landscape(self):
  q='Build a 3D room planner. Drag the props around the floor and show the object list.'
  h=route.guidance(q,True)
  for phrase in ['picking at 568x320','Arrow keys nudge','overlapping text','Move hit areas too']:
   self.assertIn(phrase,h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('568x320',route.guidance('Build a 3D viewer. Drag to orbit the camera.',True))
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  out=f.read_text(encoding='utf8').replace('301','306').replace('296','301').replace('if n>295:', 'if n>303:')
  Path(f.name).write_text(out,encoding='utf8')
dest=Path('UX-Instinct-v2.17.71-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())

