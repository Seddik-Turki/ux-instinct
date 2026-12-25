from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-131')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()
start=src.index("  cue+='If prose and chat coexist")
end=src.index(" if has(r'standalone|single.file',text) and has('html',text) and has('textareas?",start)
src=src[:start]+r"""  standalone=has(r'standalone|single.file',text) and has('html',text)
  plain=not has(r'i?frames?|srcdoc|embedded (?:documents?|pages?|content)|contenteditable|prosemirror|tiptap|codemirror|monaco|shadow dom|rich.text',text)
  cue+='For prose and chat, isolate native history for these two only. Type in both. Undo prose then chat. Redo both. Check focus and values via browser Undo and shortcuts separately. '
  if standalone:
   cue=cue.replace('Use distinct text controls. ','').replace('Where projects exist, switch mid-draft and return. ','Switch projects mid-draft and return. ')
   cue+='Check scripts parse, editors open and 320px fit. Use addEventListener for compositionend. Verify IME commit on reload. '
   if plain:
    cue+='If both are open, use one titled srcdoc iframe each. Keep Tab order. Use source-checked postMessage, never use contentDocument. '
  if has(r'yield|quantity|quantities|servings?|portions?',text):
   cue+='Use native number inputs. Test Up/Down with drafts. '

"""+src[end:]
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.23 candidate',b'2.17.24 candidate').replace(b'Metadata alone',b'In a standalone plain-text demo with both editors visible, use separate editing documents for prose and chat and keep the original labels and tab order. A shortcut listener alone can pass Ctrl+Z while browser Undo still targets the last edit in a different field. Check both independently. Verify a confirmed IME composition persists on reload, and check that the connection switch fits narrow phone screens. Metadata alone')
data['test_parallel_editors.py']=('''import unittest
from package import route
class Editors(unittest.TestCase):
 def test_history(self):
  q='''+repr(Path('../research-128/brief.txt').read_text().strip())+'''
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),1450)
  for s in ['compositionend','320px','addEventListener','one titled srcdoc iframe each','Tab order','browser Undo','shortcuts separately','never use contentDocument']:
   self.assertIn(s,h)
  for v in [q+' No iframes.',q+' Use a rich-text editor.',q+' Use Tiptap.',q+' Use contenteditable.',q.replace('standalone HTML','React')]:
   self.assertNotIn('srcdoc iframe',route.guidance(v,True))
''').encode()

dest='UX-Instinct-v2.17.24-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
rows=run(load(Path('release/package/route.py')),cases+examples)
Path('after.json').write_text(json.dumps(rows,indent=2))
print('misses',[(i,x['topics']) for i,x in enumerate(rows) if x['active']!=x['want']])
def hook(p,q):
 r=subprocess.check_output([sys.executable,str(p),'hook-inline'],input=json.dumps({'prompt':q}),encoding='utf8')
 return json.loads(r)['hookSpecificOutput']['additionalContext']
for study in [108,113,114,119,122,128]:
 prompt=Path('../research-'+str(study)+'/brief.txt').read_text().strip()
 h=hook(Path('release/package/route.py'),prompt)
 assert hook(Path('release/ux-instinct/scripts/route.py'),prompt)==h
 if study in [122,128]:
  assert 'native number inputs' in h and len(h)<=1450
  Path('revised.txt').write_text(h)
 else:assert hook(prev/'release/package/route.py',prompt)==h,study
 print(study,len(h))







