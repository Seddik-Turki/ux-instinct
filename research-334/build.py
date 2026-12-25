from pathlib import Path
import hashlib,zipfile
base=Path('../research-333')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='bf9e5652150fbcef8f4cebcb5504d55aaaa42c842651494f03a807e554e3c7b5'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.79 candidate',b'2.17.80 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a=' editor_ui=has('
 assert s.count(a)==1
 s=s.replace(a,r""" # A script inside a production workspace can be editable prose.
 if has(r'3[- ]?d|webgl',text) and has(r'set design|productions?|theat(?:re|er)|film|stage|rehearsal',text) and has(r'workspace|planner|studio|app|editor',text) and has(r'chat|messaging',text) and not has(r'python|javascript|powershell|shell|bash|node\.?js|automation|deploy|run the script',text):
  text=re.sub(r'\b((?:edit|write|draft|update) (?:(?:a|the) )?)script(?=[.,;!?]|$| and\b)',r'\1screenplay',text)
"""+a)
 a='  if not ids:return \'\''
 assert s.count(a)==1
 s=s.replace(a,a+r"""
  # Render caps the selected topics. Use the original hits to keep an editable
  # scene and its conversation together even when a media topic ranked higher.
  if scene and 'manipulation' in matched and matched & {'chat','outbox'} and not detail:
   raw=' '.join(msg.lower().split())
   if has(r'drag(?:ging)?|move|moving|reposition(?:ing)?|place|arrange',raw) and not has(r'read.only|view.only|no chat|without chat|(?:never|cannot|disable|avoid|no|without|not) (?:\w+ ){0,3}(?:drag\w*|mov\w*|place\w*|reposition\w*)',raw):
    cue=('UX Instinct - Design first. Preserve styling. Finish the main flow first. Use existing controls. Check short and narrow layouts for overlapping labels. '
         'Separate scene, camera and text history per project. Only the grabbing pointer moves the object. Release commits one changed pose. Escape, blur, cancel or lost capture restores pose and keeps redo. On resize remap last pointer before move/up. Test 2px after orbit and resize. '
         'Focus a picked object. Arrow keys nudge in screen axes. Group repeats per press. Ctrl/Cmd+Z and Shift redo only in scene focus. Never intercept typing or IME. '
         'Isolate undo per field and project. Test browser Undo after switching from chat to prose. Save only changed fields. Preserve newer edits on switch, reload and tab close. Never persist preedit. Keep competing drafts selectable after reopening. '
         'Send once per project and draft revision. Retire sent history even on remote Send. Keep later typing and intentional repeats.')
    if 'outbox' in matched:
     cue+=' Clear only after durable queue commit. Respect Offline until reconnect. Retry with the same ID.'
    return cue
""")
 s=s.replace('scrollbar|timeline|maps?', 'scrollbar|chat panels?|chat windows?|timeline|maps?')
 data[k]=s.encode()
data['test_combined_scene.py']=b"""import unittest
from package import route
class Combined(unittest.TestCase):
 def test_combined(self):
  for obj in ['script','production notes','screenplay']:
   q='Build a 3D set design workspace for three productions. Drag props across the floor, orbit the camera, edit the '+obj+' and chat with the director. Include an offline switch and localStorage.'
   h=route.guidance(q,True)
   for key in ['grabbing pointer','screen axes','Undo','remote Send','queue commit']:
    self.assertIn(key,h)
   self.assertLessEqual(len(h),route.LIMIT)
   for x in ['view the props','drag to orbit','move the camera','drag the chat panel','never drag props','read-only props']:
    self.assertNotIn('remote Send',route.guidance(q.replace('Drag props',x),True))
 def test_code(self):
  self.assertFalse(route.guidance('Write a script for a 3D production workspace with chat to deploy with bash.',True))
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('333','334').replace('332','333'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.80-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
