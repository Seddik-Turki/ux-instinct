from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-125')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()
pos=src.index("  if has(r'yield|quantity",src.index('def field_guidance'))
src=src[:pos]+"""  if has(r'standalone|single.file',text) and has('html',text):
   cue+='Check final scripts parse and editors open. '
"""+src[pos:]
pos=src.index(" return stage+",src.index('def field_guidance'))
src=src[:pos]+"""  if prose_list(text) and not has(r'textareas?',text):
   cue+='With offline banners visible, click Send at its center. Keep footers clear of controls and totals at short heights. '
"""+src[pos:]
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.22 candidate',b'2.17.23 candidate').replace(b'Metadata alone',b'Try the offline state after typing at a short window height. Check that the footer covers neither totals nor the center of Send. Verify final standalone scripts parse and editors initialize. Metadata alone')
data['test_offline_layout.py']=('''import unittest
from package import route
class Layout(unittest.TestCase):
 def test_layout(self):
  q='''+repr(Path('../research-128/brief.txt').read_text().strip())+'''
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),1450)
  for s in ['click Send at its center','scripts parse','short heights','native number inputs','source-checked','isolate native history']:
   self.assertIn(s,h)
  self.assertNotIn('scripts parse',route.guidance(q.replace('standalone HTML','React'),True))
  self.assertNotIn('click Send at its center',route.guidance('Build an office workspace. Edit the title and project notes and chat about them.',True))
''').encode()

dest='UX-Instinct-v2.17.23-candidate.zip'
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





