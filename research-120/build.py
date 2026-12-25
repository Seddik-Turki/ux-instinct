from pathlib import Path
import zipfile,json,sys,subprocess
prev=Path('../research-118')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()
pos=src.index(" if has(r'local ?storage",src.index('def field_guidance'))
src=src[:pos]+Path('scope.txt').read_text()+src[pos:]
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.19 candidate',b'2.17.20 candidate').replace(b'## Writing alongside chat',b'''## Native history in self-contained textarea demos

For a standalone HTML workspace with separate textareas, verify native browser commands in addition to shortcuts. Type in notes and chat, then focus notes and undo. Focus chat and undo. Redo notes followed by chat. Compare both fields and focus at each step. If isolating native editing documents, preserve the layout, accessible names and tab order. Use source-checked messages between a sandboxed preview and each nested field. Never weaken the preview sandbox.

## Writing alongside chat''')
test=data['test_field_scope.py']
assert test.count(b'self.assertNotIn("iframe",text)')==1
data['test_field_scope.py']=test.replace(b'self.assertNotIn("iframe",text)',b'self.assertEqual("iframe" in text,"standalone HTML" in q and "textarea" in q)')
q=Path('brief.txt').read_text().strip()
data['test_native_scope.py']=('''import unittest
from package import route
class Native(unittest.TestCase):
 def test_scope(self):
  q='''+repr(q)+'''
  for x in [q,q.replace('standalone','single-file')]:
   h=route.guidance(x,True)
   for word in ['source-checked postMessage','never contentDocument','Redo both','titled srcdoc iframe','Tab order','Exclude IME','Queue once']:
    self.assertIn(word,h)
   self.assertLessEqual(len(h),1450)
  for x in [q.replace('standalone',''),q.replace('textarea','input'),q+' No iframes.',q+' No embedded content.',q+' Use contenteditable.',q+' Use a Shadow DOM.','Build a chat with a textarea in standalone HTML.']:
   self.assertNotIn("srcdoc iframe",route.guidance(x,True))
''').encode()
dest='UX-Instinct-v2.17.20-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
def hook(p,q):
 r=subprocess.check_output([sys.executable,str(p),'hook-inline'],input=json.dumps({'prompt':q}),encoding='utf8')
 return json.loads(r)['hookSpecificOutput']['additionalContext']
for study in [108,113,114,119]:
 prompt=Path('../research-'+str(study)+'/brief.txt').read_text().strip()
 h=hook(Path('release/package/route.py'),prompt)
 assert hook(Path('release/ux-instinct/scripts/route.py'),prompt)==h
 if study==119:
  assert 'srcdoc iframe' in h and len(h)<=1450
  Path('revised.txt').write_text(h)
 else:assert hook(prev/'release/package/route.py',prompt)==h
 print(study,len(h))

