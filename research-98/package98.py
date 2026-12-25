from study import *
import revised
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
assert read(root/'followup.json')==json.loads(json.dumps(revised.sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
route=get(root/'fix/route.py').replace('screen|slider|handles?', 'screens?|sliders?|handles?').replace('map|to (?:orbit','maps?|cards?|tracks?|icons?|badges?|windows?|to (?:orbit')
for sub in ['package','ux-instinct/scripts']:
 assert data[sub+'/route.py']==(root/'candidate/route.py').read_bytes()
 data[sub+'/route.py']=route.encode()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.6 candidate',b'2.17.7 candidate').replace(b'## Native editing history experiment',b'''## Movement in a 3D workspace

Dragging or repositioning an unfamiliar object across a physical surface can now activate manipulation and viewer guidance. The optional --inline route reuses the existing short 3D guidance. Verify an interrupted move restores the original position without consuming redo, and that switching the camera preserves the placement. Check text undo separately. Evidence covers a stage planner, with earlier work on shelving.

## Native editing history experiment''')
cases=read(root/'routing.json')
data['test_spatial.py']=('''import unittest
from package import route
class Spatial(unittest.TestCase):
 def test_surface(self):
  for q,want in '''+repr([(x['prompt'],x['want']) for x in cases])+''':
   with self.subTest(q=q):
    self.assertEqual('manipulation' in route.plan(q)[0],want)
 def test_stage(self):
  self.assertEqual(route.guidance('''+repr(prompt('stage1'))+''',True),'''+repr(get(root/'revised.txt').strip())+''')
''').encode()
dest='UX-Instinct-v2.17.7-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for q,h in [(prompt('stage1'),get(root/'revised.txt').strip())]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}'/('followup.txt' if i==91 else 'proposed.txt')).strip()) for i in (88,89,91,97)]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=q,encoding='utf8').strip()==h
