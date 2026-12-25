from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-156')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()

def patch(a,b):
 global src
 assert src.count(a)==1,(a,src.count(a))
 src=src.replace(a,b)

anchor=" if has(r'static (?:infographic"
patch(anchor,""" if has(r'museums?|exhibits?|exhibitions?|curators?|artifacts?|artworks?',text):
  text=re.sub(r'\\bgallery (?=location|address|number|wing|floor|room)','museum ',text)

"""+anchor)
patch(" topics=set(ids)\n if 'feed' in topics", """ topics=set(ids)
 if {'outcome','outbox'}<=topics and has(r'outbox',msg.lower()) and not has(r'email|newsletter|undo send|scheduled send|publish(?:ing)?|file transfers?|uploads?|imports?|exports?',msg.lower()):
  topics.remove('outcome')
 if 'feed' in topics""")
anchor=" # Artwork requested inside an interactive product should not silence editor checks."
patch(anchor,anchor+"""
 text=re.sub(r'\\billustration of (?:each|its|the|a|an) (?:[\\w-]+ ){0,2}(?:sculpture|specimen|artifact|artwork|object|exhibit|product|plant|item)\\b','artwork',text)""")
anchor=" return stage+'Then, before finishing, apply this when relevant. '+cue+"
patch(anchor,""" if 'outcome' in ids and 'outbox' in ids:
  cue=cue.replace('Keep controls and totals clear at short heights.', 'Keep controls clear at short heights.')
  if 'native number inputs' in cue:cue=cue.replace('Switch mid-draft and return. ','')
  cue+='Show queued/sent/failed and Retry per item. '
"""+anchor)
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.30 candidate',b'2.17.31 candidate')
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
dest='UX-Instinct-v2.17.31-candidate.zip'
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







