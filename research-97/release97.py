from study import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
with zipfile.ZipFile(archive) as z:data={n:z.read(n) for n in z.namelist()}
new=get(root/'candidate/route.py')
old=data['package/route.py'].decode().replace(chr(13),'')
def cue(s):
 a=s.index("    cue=('Keep native typing.")
 return s[a:s.index("   return (stage+",a)]
assert new.replace(cue(new),cue(old))==old
cond="""    isolated=(re.search(r'\\bstandalone\\b',msg,re.I) and re.search(r'\\btextareas?\\b',msg,re.I)
              and re.search(r'\\bhtml\\b',msg,re.I)
              and not re.search(r'\\b(?:i?frames?|srcdoc|contenteditable|prosemirror|tiptap|codemirror|monaco|shadow dom)\\b',msg,re.I))
    if isolated:
"""
indent=lambda x:''.join(' '+line for line in x.splitlines(True))
route=old.replace(cue(old),cond+indent(cue(new))+'    else:\n'+indent(cue(old)))
for sub in ['package','ux-instinct/scripts']:
 assert data[sub+'/route.py'].decode().replace(chr(13),'')==old
 data[sub+'/route.py']=route.encode()
for doc in ['README.md','INSTALL.md']:
 data[doc]=data[doc].replace(b'2.17.5 candidate',b'2.17.6 candidate').replace(b'## Independent undo in mixed workspaces',b'''## Native editing history experiment

When the existing mixed editor and chat route also sees standalone HTML and textarea requirements, --inline suggests a separate editing document per field and room. Explicit frame requirements and named editor technologies skip this experiment. The default detailed mode stays unchanged. This is an experimental pattern for synthetic standalone apps. Check your embedding policy, safe handling of pasted content, frame lifecycle, screen reader navigation, text scaling, composition and recovery on target browsers. The evidence covers one synthetic prompt in Edge.

## Independent undo in mixed workspaces''')
data['test_inline_scoped.py']=data['test_inline_scoped.py'].replace(b"'selections'",b"'selection'")
data['test_inline_documents.py']=('''import unittest
from package import route
class DocumentHistory(unittest.TestCase):
 def test_documents(self):
  q='''+repr(prompt('cue'))+'''
  self.assertEqual(route.guidance(q,True),'''+repr(get(root/'proposed.txt').strip())+''')
  self.assertNotIn("srcdoc",route.guidance(q))
  for brief in [q.replace("standalone",""),q.replace("textarea","control"),q.replace("HTML","document"),q+" No iframes.",q+" Use TipTap.",q+" Avoid frames.",q+" Use contenteditable."]:
   self.assertNotIn("srcdoc",route.guidance(brief,True))
''').encode()
dest='UX-Instinct-v2.17.6-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,content in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),content,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
for sub in ['package','ux-instinct/scripts']:
 for q,h in [(prompt('cue'),get(root/'proposed.txt').strip()),(get(root.parent/'research-91/brief.txt').strip(),get(root.parent/'research-91/followup.txt').strip())]+[(get(root.parent/f'research-{i}/brief.txt').strip(),get(root.parent/f'research-{i}/proposed.txt').strip()) for i in (88,89)]:
  assert subprocess.check_output([sys.executable,'-X','utf8','release/'+sub+'/route.py','inline'],input=q,encoding='utf8').strip()==h

