from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-179')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()

def patch(a,b):
 global src
 assert src.count(a)==1,(a,src.count(a))
 src=src.replace(a,b)


patch('def object_rows(msg):',Path('recovery.txt').read_text()+'\ndef object_rows(msg):')
patch("  if m[0]=='table' and re.search",r'''  if re.match(r' (?:of |for )?(?:[\w-]+ ){0,2}presets?\b',after):continue
  if m[0]=='table' and re.search''')
patch("  objects=r'(?:cabinets?", "  objects=r'(?:set pieces?|tents?|(?:exhibit )?displays?(?= by dragging)|cabinets?")
patch("names=r'(?:objects?|props?|pieces?", "names=r'(?:objects?|props?|tents?|pieces?")
patch("if match[0].startswith(('scene ','object '))", "if match[0].startswith(('scene ','object ')) or (match[0]=='outliner' and has(names,before))")
patch(' ids,body=render([h[3] for h in hits],scene,indexed,detail)', ''' if scene and object_rows(text) and {'selectiontree','manipulation','media'}<={h[3] for h in hits}:
  hits.sort(key=lambda h:h[3]=='media')
 ids,body=render([h[3] for h in hits],scene,indexed,detail)''')
patch("    if object_rows(msg):", "    cue+=local_layout_recovery(msg)\n    if object_rows(msg):")
patch("Leave text inputs alone.'", "Leave text inputs alone.'+local_layout_recovery(msg)")
data['test_layout_recovery.py']=Path('new_tests.txt').read_bytes()
for name in ['test_named_layout.py','test_spatial.py']:
 old=b'grabbing only during a drag. Make existing object names'
 assert data[name].count(old)==1
 data[name]=data[name].replace(old,b'grabbing only during a drag. For this standalone planner, if local saving fits, restore committed prop positions on reload. Scope by project. Save on drop, keyup, Undo and Redo, never mid-drag. Handle unavailable storage. Make existing object names')
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.36 candidate',b'2.17.37 candidate')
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
dest='UX-Instinct-v2.17.37-candidate.zip'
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
 elif study in [113,114]:
  prev_hint=hook(prev/'release/package/route.py',prompt)
  extra=load(Path('release/package/route.py')).local_layout_recovery(prompt)
  assert extra and h.count(extra)==1 and h.replace(extra,'')==prev_hint and len(h)<=1450,study
 else:assert hook(prev/'release/package/route.py',prompt)==h,study
 print(study,len(h))







