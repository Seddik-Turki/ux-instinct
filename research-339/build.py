from pathlib import Path
import hashlib,zipfile
base=Path('../research-336')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='6361ab296ef03faa69ad05a62085a5ca3acbc0ed9168f24d93dd6b0d115f65a6'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.81 candidate',b'2.17.82 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 def swap(a,b):
  global s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 swap("  spatial=r'(?:drag(?:ging)?",r"""  # Only treat board pieces as scene content when a physical board is explicit.
  if has(r'(?:tabletop|board game|game board)',text) and has(r'(?:move|drag|place) (?:the )?(?:tokens?|pawns?) (?:around|across|on|onto) (?:the )?board',text) and not has(r'(?:no|never|automatically|not|cannot|without|avoid|disable|do not) (?:\w+ ){0,3}(?:move|drag|place)',text):
   include('manipulation')
   include('media')
  spatial=r'(?:drag(?:ging)?""")
 swap('(?:stage|floor|ground|terrain|platform|deck|pitch|grass|tabletop|workbench|grid|ground plane)', '(?:stage|floor|ground|terrain|platform|deck|pitch|grass|tabletop|workbench|grid|ground plane|hall)')
 swap("  if scene and 'manipulation' in matched and matched & {'chat','outbox'} and not detail:",r"""  if scene and 'manipulation' in matched and not matched & {'chat','outbox'} and re.search(r'\b(?:and|can|let them) message (?:the|a|our|their) [\w-]+\b',msg,re.I):
   # Validate the recipient phrasing against the normal conversation router.
   normalized=re.sub(r'\bmessage (?=(?:the|a|our|their) [\w-]+\b)','chat with ',msg,flags=re.I)
   other=set()
   _,_,_,flags=plan(normalized,matched=other)
   if 'chat' in other:
    matched.update(other & {'chat','outbox'})
    detail=flags
  if scene and 'manipulation' in matched and matched & {'chat','outbox'} and set(detail)<={'--files','--thread'}:""")
 swap('drag(?:ging)?|move|moving|reposition(?:ing)?|place|arrange','drag(?:ging|gable|ged|s)?|mov(?:e[ds]?|ing|able)|reposition(?:ing|ed|able|s)?|place[ds]?|arrange[ds]?')
 swap('read.only|view.only|no chat|without chat|(?:never','read.only|view.only|(?:no|without|exclude|omit|disable) (?:any |team |group )?(?:chat|messaging)|(?:never')
 swap('Escape, blur, cancel or lost capture restores pose and keeps redo.', 'Escape, focus leaving the scene (Tab too), cancel or lost capture restores pose and keeps redo. Ignore late release.')
 swap('Isolate undo per field and project. Test browser Undo after switching from chat to prose.', 'Isolate history per field and project. Native undo can cross fields. Type prose, then chat, refocus prose and undo/redo only prose. Test browser Undo and shortcuts separately. Keep the draft unchanged.')
 swap("    return cue\n\r\n\r\n  tested=", """    if '--files' in detail:cue+=' Keep picked files per draft. Use a real file picker.'
    if '--thread' in detail:cue+=' Follow reply IDs to exact messages and back to the same offset.'
    assert len(cue)<=LIMIT
    return cue


  tested=""")
 data[k]=s.encode()
data['test_mixed_targets.py']=b"""import unittest
from package import route
class MixedTargets(unittest.TestCase):
 def test_together(self):
  for scene in ['Reposition furniture on the floor','Move pawns across the board in a tabletop game','Drag booths around the hall','Add draggable objects']:
   q='Create a 3D workspace. '+scene+', edit notes and chat with the planner. Include threaded replies, attachments and an offline switch.'
   h=route.guidance(q,True)
   for key in ['screen axes','focus leaving','Type prose','reply IDs','real file picker','queue commit']:
    self.assertIn(key,h)
   self.assertLessEqual(len(h),1450)
 def test_exclusions(self):
  for action in ['Drag the camera','Drag the chat panel across the hall','No draggable objects','Display movement tokens','Transfer tokens across accounts']:
   self.assertNotIn('Type prose',route.guidance('Build a 3D viewer. '+action+' and chat with the planner.',True))
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('336','339').replace('334','336'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.82-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
