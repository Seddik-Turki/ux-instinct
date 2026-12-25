from pathlib import Path
import hashlib,zipfile
src=next(Path('../research-269').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='19ec06bbacd9faa118fe0bfb255df5953ea04103336fd62d8c173ba71b40c4da'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.62 candidate',b'2.17.63 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 marker=" if scene and object_rows(text) and {'selectiontree'"
 assert s.count(marker)==1
 s=s.replace(marker,r""" # A gallery can be the physical room containing draggable objects.
 if scene and any(h[3]=='manipulation' for h in hits) and has(r'gallery',text) and object_rows(text):
  room=has(r'(?:floor of|inside|around|across|within|in|through) (?:a |the )?(?:(?:\d+(?:\.\d+)? (?:by|x) \d+(?:\.\d+)? (?:metres?|meters?|m)|museum|sculpture|art|exhibition) )?gallery',text)
  images=has(r'carousel|slideshow|lightbox|thumbnails?|(?:images?|photos?|pictures?|screenshots?|reference|portfolio|media|video|product|renders?|preview|texture) gallery|gallery (?:of|panel|grid|strip|browser|thumbnails?)|product (?:photos?|images?)|inspect (?:images|photographs|photos)',text)
  if room and not images:
   hits=[h for h in hits if h[3]!='gallery']

"""+marker)
 assert s.count("spatial=r'(?:drag(?:ging)?")==1
 s=s.replace("spatial=r'(?:drag(?:ging)?","spatial=r'(?:drag(?:ging)? (?:the )?(?:artwork|exhibits?|paintings?) (?:around|across|within|inside)(?![^.!?]{0,65}(?:gallery of|thumbnails?|carousel|reorder|photo gallery|image gallery))(?= (?:the |a |an )?(?:museum |art |exhibition |sculpture |[0-9.]+ (?:by|x) [0-9.]+ (?:metres?|meters?|m) )?gallery)|drag(?:ging)?")
 data[k]=s.encode()
data['test_gallery_space.py']=b"""import unittest
from package import route
class Space(unittest.TestCase):
 def test_room(self):
  q='Build a 3D exhibition planner. Drag exhibits around the museum gallery. Show an exhibit inventory with coordinates. Orbit the camera.'
  self.assertIn('Arrow keys nudge selection',route.guidance(q,True))
  self.assertNotIn('gallery',route.plan(q)[0])
  self.assertIn('gallery',route.plan(q+' Include a gallery of saved views.')[0])
 def test_images(self):
  self.assertIn('gallery',route.plan('Build a gallery of photographs.')[0])
"""
dest='UX-Instinct-v2.17.63-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(Path(dest).read_bytes()).hexdigest())
