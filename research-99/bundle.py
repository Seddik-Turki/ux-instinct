from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
old=data['package/route.py'].decode()
before='Autosave only changed notes and per-room drafts. Exclude IME preedit.'
after='Exclude IME preedit. Across tabs write only changed room and field keys, never whole state, even on close. Store each message by unique ID. Clear only its draft revision. Test reopening.'
assert old.replace(before,after)==get(root/'candidate/route.py')
i=old.index("   return (stage+",old.index("    if isolated:"))
route=old[:i]+"""    if re.search(r'\\blocal\\s?storage\\b',msg,re.I) and not re.search(r'\\b(?:no|without|avoid|disable|never use|do not use) (?:any )?local\\s?storage\\b',msg,re.I):
     cue=cue.replace("""+repr(before)+","+repr(after)+")\n"+old[i:]
for sub in ['package','ux-instinct/scripts']:
 assert data[sub+'/route.py']==old.encode()
 data[sub+'/route.py']=route.replace('(?:localstorage|indexeddb|browser storage)', '(?:local ?storage|session ?storage|indexeddb|browser storage)').encode()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.7 candidate',b'2.17.8 candidate').replace(b'## Movement in a 3D workspace',b'''## Independent saves in local workspaces

When --inline sees localStorage in a mixed document and chat brief, check saves from two open tabs. Store changes by room and field and messages individually. Save a note in one tab and a chat draft in another, close in both orders and reopen. Also try sending distinct messages from both tabs. Separate keys do not resolve two edits to the same draft. Test that separately.

## Movement in a 3D workspace''')
q=prompt('cue')
h=get(root/'proposed.txt').strip()
prior=get(root.parent/'research-97/proposed.txt').strip()
assert repr(prior).encode() in data['test_inline_documents.py']
data['test_inline_documents.py']=data['test_inline_documents.py'].replace(repr(prior).encode(),repr(h).encode())
data['test_local_workspace.py']=('''import unittest
from package import route
class Workspace(unittest.TestCase):
 def test_storage(self):
  q='''+repr(q)+'''
  self.assertIn('Across tabs',route.guidance(q,True))
  self.assertIn('Across tabs',route.guidance(q.replace("localStorage","local storage"),True))
  for other in ['sessionStorage','no localStorage','without local storage','IndexedDB']:
   self.assertEqual('''+repr(prior)+''',route.guidance(q.replace("localStorage",other),True))
  self.assertNotIn("Across tabs",route.guidance(q))
''').encode()
dest='UX-Instinct-v2.17.8-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for x,expected in [(q,h)]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}'/('followup.txt' if i==91 else 'revised.txt' if i==98 else 'proposed.txt')).strip()) for i in (88,89,91,98)]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=x,encoding='utf8').strip()==expected

