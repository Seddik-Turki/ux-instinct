from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-123')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()
a=src.index("  cue+='Use the existing prose field.")
b=src.index('\n',a)
src=src[:a]+r"""  cue+='If prose and chat coexist, isolate native history for these two only. Type in each, undo prose then chat, redo both in order. Check focus and both values via browser commands and shortcuts. '
  if has(r'yield|quantity|quantities|servings?|portions?',text):
   cue+='Keep native number inputs. Test Up/Down scaling with drafts intact. '
  if has(r'standalone|single.file',text) and has('html',text) and not has(r'i?frames?|srcdoc|embedded (?:documents?|pages?|content)',text):
   cue+='In opaque previews never use contentDocument. For nested fields use titled srcdoc and source-checked postMessage. '
"""+src[b:]
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.21 candidate',b'2.17.22 candidate').replace(b'Metadata alone',b'Keep native quantity inputs and check Up and Down after typing a draft. Metadata alone')
data['test_quantity.py']=('''import unittest
from package import route
class Quantity(unittest.TestCase):
 def test_scope(self):
  q='''+repr(cases[0][1])+'''
  h=route.guidance(q,True)
  for s in ['native number inputs','Up/Down','never use contentDocument','source-checked','these two only']:
   self.assertIn(s,h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('native number inputs',route.guidance('Build a newsroom with team chat. Edit the headline and article body.',True))
  self.assertNotIn('srcdoc',route.guidance(q.replace('standalone',''),True))
''').encode()

dest='UX-Instinct-v2.17.22-candidate.zip'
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
for study in [108,113,114,119,122]:
 prompt=Path('../research-'+str(study)+'/brief.txt').read_text().strip()
 h=hook(Path('release/package/route.py'),prompt)
 assert hook(Path('release/ux-instinct/scripts/route.py'),prompt)==h
 if study==122:
  assert 'native number inputs' in h and len(h)<=1450
  Path('revised.txt').write_text(h)
 else:assert hook(prev/'release/package/route.py',prompt)==h,study
 print(study,len(h))




