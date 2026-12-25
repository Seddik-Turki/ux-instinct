from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-211').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='3a86829900cf1e80d96858e98934055787fa1970a5950974445c71f8884cbae9'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
def change(n,a,b):
 s=data[n].decode()
 assert s.count(a)==1,(n,a)
 data[n]=s.replace(a,b).encode()
for n in ['README.md','INSTALL.md']:change(n,'2.17.46 candidate','2.17.47 candidate')
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 a=r"  text=re.sub(r'\bgallery (?=location|address|number|wing|floor|room)','museum ',text)"
 change(n,a,a+r"""
  if has(r'3d|three.dimensional',text) and has(r'floor|hall|room|walls?',text) and has(r'drag|reposition|place',text):
   # A physical venue may still contain a separately requested photo gallery.
   text=re.sub(r'\b(?:art|exhibition) gallery(?=[.,;!?]|$| (?:with|where|hall|space|layout|measures|in|of size)\b)','exhibition venue',text)""")
 a=r" for m in re.finditer(r'\b(?:list|table|sidebar|roster)\b',text):"
 change(n,a,r""" # Inventory alone can refer to stock. Require placed objects and coordinates.
 for m in re.finditer(r'\binventory\b',text):
  before=re.split(r'[.;!?]',text[:m.start()])[-1][-80:]
  after=re.split(r'[.;!?]',text[m.end():])[0][:100]
  if re.search(r'\b(?:no|omit|without|read.only|static|non.?interactive) (?:[\w-]+ ){0,3}$',before):continue
  if has(r'static|read.only|non.interactive|sales?|prices?|stock|textures?|materials?|orders?',after):continue
  if has(names,after) and has(r'positions?|coordinates?|locations?',after):return True
"""+a)
data['test_inventory.py']=('''import unittest
from package import route
class Gallery(unittest.TestCase):
 def test_venue(self):
  q='''+repr(Path('../research-213/brief.txt').read_text())+'''
  h=route.guidance(q,True)
  self.assertIn("Never start a move on repeat",h)
  self.assertIn("overlapping text",h)
  self.assertLessEqual(len(h),1450)
  self.assertIn("gallery",route.plan(q+" Include a photo gallery with thumbnails.")[0])
  for t in ["read-only inventory","static inventory","noninteractive inventory","stock inventory of prices for items","inventory of materials"]:
   self.assertFalse(route.object_rows(q.replace("inventory",t)),t)
  self.assertFalse(route.object_rows(q+" Mouse only."))
''').encode()
dest='UX-Instinct-v2.17.47-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
