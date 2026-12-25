from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 assert data[sub+'/library.json']==Path('candidate/library.json').read_bytes()
 data[sub+'/route.py']=Path('candidate/route.py').read_bytes()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.4 candidate',b'2.17.5 candidate').replace(b'## Messaging recovery candidate\n\nWith --inline, the editor',b'## Editor autosave candidate\n\nWith --inline, the editor')
 data[doc]=data[doc].replace(b'## Mixed editor and chat candidate',b'''## Independent undo in mixed workspaces

With --inline, the mixed editor and chat reminder now asks for undo and redo within the focused field and room. Check empty history, selection replacement and typing in groups. Try editing notes, then chat, then undoing notes before chat. Repeat in reverse order. Confirm the cursor stays in the requested field and the other draft survives reopening. Check native composition and menu actions separately.

## Mixed editor and chat candidate''')
data['test_inline_scoped.py']=('''import unittest
from package import route
class FocusedHistory(unittest.TestCase):
 def test_scoped(self):
  q='''+repr(prompt('cue'))+'''
  h=route.guidance(q,True)
  for text in ('focused field','empty history','selections','composition','sent drafts'):
   self.assertIn(text,h)
  self.assertNotIn('focused field per room',route.guidance(q))
  self.assertNotIn('focused field per room',route.guidance('Build a chat app with a message queue.',True))
''').encode()
dest='UX-Instinct-v2.17.5-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for q,h in [(prompt('cue'),get(root/'proposed.txt').strip()),(get(root.parent/'research-91/brief.txt').strip(),get(root.parent/'research-91/followup.txt').strip())]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}/proposed.txt').strip()) for i in (88,89)]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=q,encoding='utf8').strip()==h

