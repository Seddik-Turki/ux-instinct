import hashlib,zipfile,sys,json
from pathlib import Path
sys.path.insert(0,str(Path('../research-513').resolve()))
from cases_loader import load
src=Path('../research-513/UX-Instinct-v2.18.33-candidate.zip')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='6cc95e5d25d81bf5f98183015f226d90c6014d0d254829cd1c3e98e27954e1f9'
old='Compare the same phone view after typing several lines and reducing height. Keep messages, caret and Send visible. Reuse controls for shortcuts.'
new='Compare the same phone view rotated after 4 lines. Keep messages, caret and Send visible. Scroll draft to end only if already there on resize.'
print(len(old),len(new))
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 assert data[k].count(old.encode())==1
 data[k]=data[k].replace(old.encode(),new.encode())
for k in ('README.md','INSTALL.md'):data[k]=data[k].replace(b'2.18.33 candidate',b'2.18.34 candidate')
k='ux-instinct/references/visual-review.md'
data[k]=data[k].replace(b'# Visual review evidence',b'''# Visual review evidence

### Chat on a short screen
Use the existing composer and shortcut controls. Type four lines, reduce height, then rotate. Read the last line in the screenshot. A focused field can hide the actual words. Keep Send reachable and leave room to read the thread.
If the user was following the end, keep the last line in view by scrolling inside the draft after reflow. Check focus and a collapsed caret at the end before adjusting. Respect manual scrolling, earlier edits, selections and composition. Repeat after sending if the field is replaced. Compare the opening design before and after the fix.
''')
data['test_draft_view.py']=b"""from package import route
import unittest
class DraftView(unittest.TestCase):
 def test_reflow(self):
  for q in ['Build a team chat with shared drafts across tabs.', 'Build a messaging app for a studio.']:
   hint=route.guidance(q,True)
   self.assertIn('Scroll draft to end only if already there',hint)
   self.assertLessEqual(len(hint),1450)
"""
dest=Path('UX-Instinct-v2.18.34-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
a=load(Path('../research-513/release/package/route.py'))
b=load(Path('release/package/route.py'))
rows=[]
for p in sorted(Path('..').glob('research-*/brief.txt')):
 if not p.parent.name[9:].isdigit() or int(p.parent.name[9:])>516:continue
 q=p.read_text(encoding='utf8').strip()
 x,y=[m.guidance(q,True) or '' for m in (a,b)]
 assert x.replace(old,new)==y and len(y)<=1450,p
 rows.append([p.parent.name,x!=y,len(x),len(y)])
Path('delta.json').write_text(json.dumps(rows))
print(len(rows),sum(r[1] for r in rows),max(r[3] for r in rows))
