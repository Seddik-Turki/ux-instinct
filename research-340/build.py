from pathlib import Path
import hashlib,zipfile
base=Path('../research-339')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='4debe97b2d69d0eb1e4f0f41d2653fc71a8f8144d6c31f06615a9a00369ac5c3'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.82 candidate',b'2.17.83 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a=" text=editorial_action(text)"
 assert s.count(a)==2
 s=s.replace(a,a+r"""
 # Only exclude the exact declined or external chat feature, preserving any
 # independent conversation and 3D editing requirements in the same request.
 if has(r'3[- ]?d|webgl|three.dimensional',text):
  text=re.sub(r'\b(?:omit|exclude|skip|disable|without|no|do not (?:include|add)) (?:(?:the|a|any|live|built.in|team|group|integrated) ){0,3}(?:chat|messaging)(?: (?:or|and) (?:chat|messaging))?(?: (?:features?|panels?|tools?|windows?|at all|functionality))?(?=$|[.,;!?]| (?:and|or|but|please|in this)\b)',' ',text)
  text=re.sub(r'\bchat (?:icons?|links?|buttons?) (?:that )?(?:link(?:ing|s)?|point(?:ing|s)?|redirect(?:ing|s)?) to (?:an? |the )?(?:external |help |support ){1,3}(?:pages?|sites?|urls?|portals?)\b','support link',text)
""",1)
 a='|place[ds]?|arrange[ds]?'
 assert s.count(a)==1
 s=s.replace(a,a+'|slid(?:e[ds]?|ing)|rearrange[ds]?|translat(?:e[ds]?|ing)')
 a='(?:no|without|exclude|omit|disable) (?:any |team |group )?(?:chat|messaging)|'
 assert s.count(a)==1
 s=s.replace(a,'')
 data[k]=s.encode()
data['test_scene_exclusions.py']=b"""import unittest
from package import route
class SceneExclusions(unittest.TestCase):
 def test_exclude(self):
  q='Build a 3D scene editor. Drag props across the floor. '
  for phrase in ['No chat or messaging.','Omit the chat feature.', 'Show a chat icon linking to an external help page.', 'Without integrated chat.', 'Exclude the team chat panel.']:
   h=route.guidance(q+phrase,True)
   self.assertNotIn('remote Send',h)
   self.assertIn('grabbing pointer',h)
  for phrase in ['Include chat. No chat notifications.', 'Omit the chat panel, but add a group chat in its own window.']:
   self.assertIn('remote Send',route.guidance(q+phrase,True))
 def test_slide(self):
  q='Build a 3D kitchen editor. Users slide objects along the floor and chat with the designer.'
  self.assertIn('remote Send',route.guidance(q,True))
"""
for f in base.glob('*.py'):
 if f.name not in ['generate.py','build.py']:
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('339','340').replace('336','339'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.83-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
