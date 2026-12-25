from pathlib import Path
import hashlib,json,zipfile,sys,subprocess
sys.path.insert(0,str(Path('../research-513').resolve()))
from cases_loader import load
src=Path('../research-523/UX-Instinct-v2.18.36-candidate.zip')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='c0ce459f0fc72359580fb2b90d0798a311dcd3fdd3a1af40afb3082fa419dbf1'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 old="r'(?:drag|dragging) '+which+leaf+r' (?:open"
 assert s.count(old)==1
 s=s.replace(old,"r'(?:drag|dragging) '+which+r'(?:(?:outer|inner) )?'+leaf+r' (?:independently )?(?:open")
 anchor="  if len(focus+specific)<=LIMIT:cue=focus+specific"
 assert s.count(anchor)==1
 s=s.replace(anchor,anchor+"""
 if inline and cue:
  # Only amend an interaction already selected by the router.
  extra=''
  if 'focused scene or angle slider' in cue and 'Arrow keys nudge.' in cue and angular_edit(msg.lower()):
   extra=' Tab at 680x360. Fit model + slider. Reserve control space before sizing the canvas and its wrapper. Keep captions off the artwork. Reveal both on keyboard focus without moving the page on drag or resetting zoom.'
  elif 'Keep drafts per room' in cue and 'caret and Send visible' in cue:
   extra=' Keep the conversation prominent. Check phone icons render. Keep any jump button clear of messages and reactions as the thread scrolls.'
  if len(cue+extra)<=LIMIT:cue+=extra
  elif extra.startswith(' Tab at 680x360.') and len(cue)+len(specific_short := ' Tab at 680x360. Fit model + slider.')<=LIMIT:cue+=specific_short""")
 data[k]=s.encode()
for k in ('README.md','INSTALL.md'):
 data[k]=data[k].replace(b'2.18.36 candidate',b'2.18.37 candidate').replace(b'The separate inline router and project hook deliver the same instructions as 2.18.35.',b'The inline prompt hook adds short visual checks for room drafts and adjustable 3D parts when the relevant interaction is active and space permits.')
data['test_short_views.py']=b"""import unittest
from package import route
class ShortViews(unittest.TestCase):
 def test_scene(self):
  q='Build a 3D product configurator. Orbit a divider, drag each outer panel independently about its vertical hinge and set its angle in degrees.'
  s=route.guidance(q,True)
  self.assertIn('Reserve control space',s)
  self.assertIn('Arrow keys nudge.',s)
  self.assertLessEqual(len(s),1450)
 def test_hinge_phrasing(self):
  for part in ['each outer panel independently','the inner door','both wings independently','each left panel']:
   text='Build a 3D product viewer. Drag '+part+' about its vertical hinge.'
   self.assertTrue(route.angular_edit(text.lower()),text)
  for prefix in ['Do not ', 'Never ', 'Show footage of a customer who can ', 'Do not allow customers to ']:
   text='Build a 3D camera viewer. '+prefix+'drag each outer panel independently about its vertical hinge.'
   self.assertFalse(route.angular_edit(text.lower()),text)
 def test_rooms(self):
  s=route.guidance('Build a team chat with shared drafts across tabs.',True)
  self.assertIn('jump button clear',s)
  self.assertIn('Never revive A.',s)
  self.assertLessEqual(len(s),1450)
 def test_skip(self):
  for q in ['Build a static poster.', 'Create a 3D read-only viewer. Orbit the model.', 'Document a messaging app with rooms.', 'Implement only the chat backend.', 'Make a carousel of product photos.']:
   s=route.guidance(q,True) or ''
   self.assertNotIn('jump button clear',s)
   self.assertNotIn('Reserve control space',s)
"""
dest=Path('UX-Instinct-v2.18.37-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
a=load(Path('../research-523/release/package/route.py'))
b=load(Path('release/package/route.py'))
rows=[]
for p in sorted(Path('..').glob('research-*/brief.txt')):
 if not p.parent.name[9:].isdigit() or int(p.parent.name[9:])>516:continue
 q=p.read_text(encoding='utf8').strip()
 x,y=[m.guidance(q,True) or '' for m in (a,b)]
 assert y.startswith(x) and len(y)<=1450,p
 rows.append([p.parent.name,x!=y,len(x),len(y)])
Path('delta.json').write_text(json.dumps(rows))
print(len(rows),sum(r[1] for r in rows),max(r[3] for r in rows))
for f in ['screen','wardrobe']:
 q=Path(f+'.txt').read_text().strip()
 cue=b.guidance(q,True)
 print(f,len(cue),cue[-175:])
 assert ('Reserve control space' if f=='screen' else 'jump button clear') in cue
 for path in ['package','ux-instinct/scripts']:
  out=subprocess.check_output([sys.executable,'release/'+path+'/route.py','hook-inline'],input=json.dumps(dict(prompt=q)),encoding='utf8')
  assert json.loads(out)['hookSpecificOutput']['additionalContext']==cue
 Path(f+'-cue.txt').write_text(cue)
print(hashlib.sha256(dest.read_bytes()).hexdigest())

