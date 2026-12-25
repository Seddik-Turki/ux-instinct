from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-159')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()

def patch(a,b):
 global src
 assert src.count(a)==1,(a,src.count(a))
 src=src.replace(a,b)


a=src.index(' text=re.sub(',src.index('# Artwork requested inside'))
b=src.index('\n',a)
src=src[:a]+r""" # Distinguish a requested illustration from artwork inside a working app.
 if has(r'(?:create|build|generate|make|design|draw|render) (?:an? |the )?(?:[\w-]+ ){0,3}illustration of',text):return False
 text=re.sub(r'\b(?:include|add|show|display|has|have|give each [\w-]+) (?:an? |the )?(?:[\w-]+ ){0,3}illustration of (?:each|its|the|a|an) (?!(?:[\w-]+ ){0,3}(?:editor|app|screen|dialog|interface|dashboard|chat|workspace|site|page|form|window)\b)(?:[\w-]+ ){0,2}[\w-]+(?=[.,;!]|$| (?:on|in|for|with|per|beside|alongside)\b)','include artwork',text)""" + src[b:]
patch('review text|descriptions?', 'review text|(?:field|fitting|production|release|case) notes|descriptions?')
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.31 candidate',b'2.17.32 candidate')
data['test_delivery_boundary.py']=('''import unittest
from package import route
class Delivery(unittest.TestCase):
 def test_checks(self):
  q='''+repr(Path('../research-139/brief.txt').read_text())+'''
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),1450)
  for word in ['keep any iframe','replace matching input','without clicking','Never steal focus','direct Send click','self.origin','rebind handlers','newer drafts','source-checked']:
   self.assertIn(word,h)
  self.assertNotIn('srcdoc',route.guidance(q+' No iframes.',True))
''').encode()
data['test_artwork_routing.py']=Path('routing_tests.txt').read_bytes()
dest='UX-Instinct-v2.17.32-candidate.zip'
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
for study in [108,113,114,119,122,128,139]:
 prompt=Path('../research-'+str(study)+'/brief.txt').read_text().strip()
 h=hook(Path('release/package/route.py'),prompt)
 assert hook(Path('release/ux-instinct/scripts/route.py'),prompt)==h
 if study in [122,128,139]:
  assert 'native number inputs' in h and len(h)<=1450
  Path('revised.txt').write_text(h)
 else:assert hook(prev/'release/package/route.py',prompt)==h,study
 print(study,len(h))







