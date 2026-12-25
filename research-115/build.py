from pathlib import Path
import json,zipfile,importlib.util,sys
prev=Path('../research-114')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
s=data['package/route.py'].decode()
s=s.replace('def guidance(msg,',Path('recognize.txt').read_text()+'\ndef guidance(msg,')
a=s.index("    if re.search(r'\\b(?:list|table|sidebar|roster)")
s=s[:a]+"    if object_rows(msg):"+s[s.index('\n',a):]
s=s.replace('platform|deck|tabletop','platform|deck|pitch|grass|tabletop')
s=s.replace("  spatial=r'",r"""  if has(r'drag (?:the |a |an )?(?:model|scene|object) to (?:rotate|pan|orbit) (?:the )?(?:view|camera)',text):
   text=re.sub(r'\bdrag (?:the |a |an )?(?:model|scene|object) to (?:rotate|pan|orbit) (?:the )?(?:view|camera)\b','orbit the camera',text)
  spatial=r'(?:drag(?:ging)? (?:the )?[a-z-]+ around(?=[^.!?]{0,65}(?:positions?|coordinates?))|'+r'""")
s=s.replace("grid|ground plane)'","grid|ground plane))'")
for sub in ['package','ux-instinct/scripts']:data[sub+'/route.py']=s.encode()
for name in ['README.md','INSTALL.md']:
 data[name]=data[name].replace(b'2.17.16 candidate',b'2.17.17 candidate').replace(b'## Named layouts',b'## Object lists\n\nUse existing equipment names for keyboard selection. Leave unrelated panels and physical tables alone.\n\n## Named layouts')
rows=json.loads((prev/'transfer.json').read_text())
data['test_scene_rows.py']=('''import unittest
from package import route
class Rows(unittest.TestCase):
 def test_targets(self):
  for q,want in '''+repr([(x['q'],bool(x['expected'])) for x in rows])+''':
   with self.subTest(q=q):self.assertEqual("Make existing object names" in route.guidance(q,True),want)
''').encode()
dest='UX-Instinct-v2.17.17-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
sys.path.insert(0,'release')
from package import route
for x in rows:
 x['results'].append('Make existing object names' in route.guidance(x['q'],True))
 if x['results'][-1]!=x['expected']:print(x['q'],route.plan(x['q'])[0])
print([sum(x['expected']==x['results'][j] for x in rows) for j in range(3)])
Path('rows.json').write_text(json.dumps(rows,indent=2))
for n in [113,114]:
 d=Path('../research-'+str(n))
 assert route.guidance((d/'brief.txt').read_text().strip(),True)==(d/'revised.txt').read_text().strip()


