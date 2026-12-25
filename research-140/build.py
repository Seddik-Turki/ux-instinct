from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-137')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()
import re
src=re.sub(r"^  text=re.sub\(r'.*?for each batch .*?$",'',src,flags=re.M)
src=src.replace(" if not intent(text):return [],'',False,[]",r''' # A single named batch is a record. Keep separate bulk verbs and selected-row actions.
 text=re.sub(r'\b(?:for|in) each batch (?=edit (?:the )?(?:name|title|quantity|instructions|notes)\b)(?![^.!?]{0,80}\bselected\b)','for each record ',text)
 if not intent(text):return [],'',False,[]''')
place=src.index(" if has(r'(?:marketing|landing|promotional)",src.index('def writing_with_chat'))
src=src[:place]+r''' # Artwork requested inside an interactive product should not silence editor checks.
 text=re.sub(r'\b(?:include|add|show|display) (?:an? |the )?(?:[\w-]+ ){0,3}illustration(?= (?:for each|beside|next to|alongside|per) |[.,;!]|$)','include artwork',text)
'''+src[place:]
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.25 candidate',b'2.17.26 candidate')
from check import cases as transfer
assert 'test_illustrated_records.py' not in data
data['test_illustrated_records.py']=('''import unittest
from package import route
class IllustratedRecords(unittest.TestCase):
 def test_combined(self):
  for pair,bulk,q in '''+repr(transfer)+''':
   with self.subTest(q=q):
    h=route.guidance(q,True)
    self.assertEqual('focused field' in h and 'sent message' in h,pair)
    self.assertEqual('bulk' in route.select(q)[0],bulk)
''').encode()
dest='UX-Instinct-v2.17.26-candidate.zip'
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







