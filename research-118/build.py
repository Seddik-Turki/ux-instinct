from pathlib import Path
from cases import cases,q
import zipfile,json,sys,importlib.util
prev=Path('../research-116')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
s=data['package/route.py'].decode()
s=s.replace('def guidance(msg,',Path('fields.txt').read_text()+'\ndef guidance(msg,')
marker='  mixed=not detail and not scene and mixed_history(msg,ids)'
assert s.count(marker)==1
s=s.replace(marker,marker+"""
  if not mixed and not detail and not scene and writing_with_chat(msg,ids):
   return field_guidance(msg,ids,STAGE.split('Then, before finishing, load local interaction checks')[0])""")
s=s.replace('  ids,_,scene,detail=plan(msg)',"""  ids,_,scene,detail=plan(msg)
  if not ids and re.search(r'\\bchatting with\\b',msg,re.I) and writing_with_chat(msg,['chat']):
   ids,_,scene,detail=plan(re.sub(r'\\bchatting with\\b','chat with',msg,flags=re.I))""")
for sub in ['package','ux-instinct/scripts']:data[sub+'/route.py']=s.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.18 candidate',b'2.17.19 candidate').replace(b'## Holding an arrow key',b'''## Writing alongside chat

Keep the two editing histories independent even when the app has no version browser. Type in the notes and then the chat composer. Focus the notes and undo. Check that only the notes changed, then switch projects and come back. An empty history in one field should never undo something elsewhere.

## Holding an arrow key''')
data['test_field_scope.py']=('''import unittest
from package import route
class Scope(unittest.TestCase):
 def test_targets(self):
  for target,q in '''+repr(cases)+''':
   with self.subTest(q=q):
    text=route.guidance(q,True)
    self.assertEqual("Edit notes, type a message" in text,bool(target))
    if target:
     self.assertNotIn("Preview versions",text)
     self.assertLessEqual(len(text),1450)
     self.assertNotIn("iframe",text)
     if "no autosave" in q:self.assertNotIn("Save only changed",text)
     if "offline" not in q.lower():self.assertNotIn("Queue once",text)
''').encode()
data['test_writing_examples.py']=('''import unittest
from package import route
class Examples(unittest.TestCase):
 def test_new(self):
  for want,q in '''+repr([(r['want'],r['msg']) for r in json.loads(Path('extra.json').read_text())]+[(0,'Create a chat where people write texts and share stickers.')])+''':
   with self.subTest(q=q):self.assertEqual('Scope undo and redo to the focused field' in route.guidance(q,True),bool(want))
''').encode()
dest='UX-Instinct-v2.17.19-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
def load(file):
 spec=importlib.util.spec_from_file_location('exam',file)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
before=load(prev/'release/package/route.py')
after=load('release/package/route.py')
rows=[]
for expected,msg in cases:
 got=['Scope undo and redo to the focused field' in x.guidance(msg,True) for x in [before,after]]
 rows.append(dict(q=msg,expected=expected,got=got))
 if got[-1]!=expected:print(msg[:55],after.plan(msg)[0])
print([sum(r['expected']==r['got'][j] for r in rows) for j in range(2)])
Path('cases.json').write_text(json.dumps(rows,indent=2))
Path('revised.txt').write_text(after.guidance(q,True))
for n in [108,113,114]:
 msg=Path('../research-'+str(n)+'/brief.txt').read_text().strip()
 assert before.guidance(msg,True)==after.guidance(msg,True)

