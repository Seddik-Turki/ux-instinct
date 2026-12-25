from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-194').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='d581e9c60a8fbdf18dd6dc3ed120aa7ab5d487e1a32fd4d7680725169692b2d9'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
s=data['package/route.py'].decode()
anchor=" return stage+'Then, before finishing, apply this when relevant. '+cue+"
assert s.count(anchor)==1
rule=""" # In a single editing document, even hidden inputs can consume another project's Undo.
 if 'one titled srcdoc iframe each' in cue:
  cue=cue.replace('If both are open, use one titled srcdoc iframe each.', 'Use one titled srcdoc iframe each per project.')

"""
s=s.replace(anchor,rule+anchor)
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=s.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.40 candidate',b'2.17.41 candidate')
data['INSTALL.md']+=b"""
## Switching chapters or conversations

In a standalone demo with native plain-text editors, isolate both destination and field. Mount only active editors as needed. When leaving a chapter, flush committed changes before teardown. Preserve per-project history where possible. Do not move an unfinished composition to a new destination. A hidden textarea in the same document can consume Undo even when its contents are out of sight. After switching, empty the new draft via Undo, undo once more, then redo. Check each intermediate value, focus, and what remains on reopen. Test native browser commands separately from shortcuts. Retain existing editor frameworks and their scoped history in real products.
"""
data['test_destinations.py']=('''from package import route
import unittest
class ProjectHistory(unittest.TestCase):
 def test_other_project(self):
  for q in '''+repr([Path('../research-'+str(n)+'/brief.txt').read_text() for n in [189,193]])+''':
   h=route.guidance(q,True)
   self.assertIn('one titled srcdoc iframe each per project',h)
   self.assertLessEqual(len(h),1450)
 def test_existing_editors(self):
  for name in ['ProseMirror','contenteditable','Tiptap','CodeMirror','Monaco']:
   q='Build standalone HTML to edit translations and chat using '+name+'.'
   self.assertNotIn('one titled srcdoc iframe',route.guidance(q,True))
''').encode()
dest='UX-Instinct-v2.17.41-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(dest)
