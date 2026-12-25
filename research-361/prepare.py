from pathlib import Path
import hashlib,zipfile
base=Path('../research-358')
src=next(base.glob('UX-*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='c16b020eda0c3e18fe64974f3b537fcd95b0735eca9f5383488b86f1aceba32a'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.90 candidate',b'2.17.91 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 marker='  if len(remote)<=LIMIT:return remote'
 assert s.count(marker)==1
 s=s.replace(marker,r"""  if 'Keep mounted on switch.' in remote and re.search(r'\b(?:stories|manuscripts?|articles?|chapters?|documents?|essays?)\b',msg,re.I):
   place=remote.replace('Keep mounted on switch.', 'Keep mounted on switch. Keep selection and scroll. Skip hidden resize.')
   if len(place)<=LIMIT:return place
"""+marker)
 data[k]=s.encode()
data['test_place.py']=b"""import unittest
from package import route
class Place(unittest.TestCase):
 def test_selection(self):
  q='Build a copy desk with three articles. Each has an editable manuscript and private chat with its author. Switch stories and edit the manuscript. Include offline mode. Use localStorage. Return a standalone HTML file.'
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),route.LIMIT)
  self.assertIn('Keep selection and scroll.',h)
  self.assertIn('Skip hidden resize.',h)
  self.assertIn('remote Send',h)
  self.assertNotIn('Skip hidden resize.',route.guidance('Build a public gallery of articles with no editing.',True))
"""
for f in base.glob('*.py'):
 if f.name not in ['generate.py','build.py','revise.py','prepare.py']:
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('358','361').replace('357','358'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.91-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
