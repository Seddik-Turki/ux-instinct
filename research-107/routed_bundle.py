from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
for sub in ['package','ux-instinct/scripts']:
 assert json.loads(data[sub+'/library.json'])==read(root/'candidate/library.json')
 for name in ['route.py','library.json']:data[sub+'/'+name]=(root/'candidate'/name).read_bytes()
 marker=b"cue=('Scope undo and redo to the focused field per room, even with empty history. '+history"
 assert data[sub+'/route.py'].count(marker)==1
 data[sub+'/route.py']=data[sub+'/route.py'].replace(marker,marker.replace(b"Scope undo",b"Use distinct text controls. Scope undo"))
 route=data[sub+'/route.py'].decode()
 prefix="     if re.search(r'"+r"\b(?:saved versions|version history|earlier versions)\b"+"',msg,re.I) and not re.search("
 assert route.count(prefix)==1
 route=route.replace(prefix,"     if not re.search(")
 marker="|cannot restore|versions? (?:for )?(?:viewing|preview) only)"
 assert route.count(marker)==1
 route=route.replace(marker,r"|cannot (?:be )?restor\w*|(?:history|versions?) (?:is |are )?(?:for )?(?:viewing|preview|reference|inspection) only|only (?:allow )?(?:view|preview|inspect)\w* (?:older |prior |earlier |saved |the )?(?:versions?|history)|(?:do not|don't|never|without|no|avoid|exclude|omit) (?:add |include |offer |implement |show |provide |create |support )?(?:a |the |any )?(?:restore|restoring|revert|rollback|roll back)\w*)".replace("don't",r"don.t"))
 data[sub+'/route.py']=route.encode()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.10 candidate',b'2.17.11 candidate').replace(b'## Recovery after all tabs close',b'''## Reversible document history

For local document editors with chat and saved versions, inline guidance now calls for preview and restore. Archive current notes before applying an older version in one undoable edit. Close and reopen, verify both versions in the history UI and check the unsent chat draft. Respect explicit read-only and preview-only requirements.

## Recovery after all tabs close''')
h=get(root/'proposed.txt').strip().replace('Scope undo','Use distinct text controls. Scope undo')
assert len(h)<=1450
Path('packaged.txt').write_text(h,encoding='utf8')
prev=get(root.parent/'research-101/proposed.txt').strip()
assert repr(prev).encode() in data['test_inline_documents.py']
data['test_inline_documents.py']=data['test_inline_documents.py'].replace(repr(prev).encode(),repr(h).encode())
data['test_restore_history.py']=('''import unittest
from package import route
q='''+repr(prompt('cue'))+'''
class History(unittest.TestCase):
 def test_restore(self):
  for msg in [q,q.replace("standalone",""),q.replace("localStorage","local storage")]:
   body=route.guidance(msg,True)
   for token in ["Preview versions","Archive current notes","one undoable edit","untouched chat","IME preedit","addEventListener","fresh tab","keyboard activation"]:
    self.assertIn(token,body)
   self.assertLessEqual(len(body),1450)
 def test_exclusions(self):
  for suffix in ["Preview only.","Read-only versions.","No restore.","Do not allow restoring.","Without rollback.","Never restore.","Exclude restore.","Versions for viewing only."]:
   self.assertNotIn("Archive current notes",route.guidance(q+" "+suffix,True))
  self.assertNotIn("Archive current notes",route.guidance(q.replace("localStorage","sessionStorage"),True))
  self.assertNotIn("Archive current notes",route.guidance(q,False))
''').encode()
data['test_history_phrasings.py']=("""import unittest
from package import route
q="""+repr(prompt('cue'))+"""
class VersionRouting(unittest.TestCase):
 def test_positive(self):
  for phrase in ('edit history','earlier drafts','previous versions','revision history','past drafts','dated history','saved revisions','past versions'):
   self.assertIn('Archive current notes',route.guidance(q.replace('saved versions',phrase),True))
 def test_read_only(self):
  for sentence in ('Do not add a restore button.','History is for reference only.','The versions are immutable and cannot be restored.','Only allow previewing older versions.'):
   self.assertNotIn('Archive current notes',route.guidance(q+' '+sentence,True))
""").encode()
dest='UX-Instinct-v2.17.11-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for x,expected in [(prompt('cue'),h)]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}'/('followup.txt' if i==91 else 'revised.txt' if i==98 else 'proposed.txt')).strip()) for i in (88,89,91,98)]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=x,encoding='utf8').strip()==expected
