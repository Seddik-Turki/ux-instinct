from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-160')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()

def patch(a,b):
 global src
 assert src.count(a)==1,(a,src.count(a))
 src=src.replace(a,b)


patch('stage directions|subtitles?', 'stage directions|(?:presenter|voiceover|voice-over|broadcast|radio|podcast|narration|screen|shooting|dialogue) scripts?|screenplays?|subtitles?')
start=src.index('def writing_with_chat(')
pos=src.index(" if not topics&",start)
src=src[:pos]+""" if 'sortable' in topics and prose_list(' '.join(msg.lower().split())):topics.discard('sortable')
"""+src[pos:]
patch(" return stage+'Then, before finishing, apply this when relevant. '+cue+", """ if 'sortable' in ids:
  cue=cue.replace('Switch mid-draft and return. ','').replace('Keep controls and totals clear at short heights.','Keep controls clear.')
  cue+='Offer keyboard moves via Alt+Up/Down on handles. Preserve IDs, drafts and focus. '
 return stage+'Then, before finishing, apply this when relevant. '+cue+""")
patch('article text and chat', 'article (?:text|body) and chat')
data['test_sortable_prose.py']=Path('new_tests.txt').read_bytes()
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.32 candidate',b'2.17.33 candidate')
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
dest='UX-Instinct-v2.17.33-candidate.zip'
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







