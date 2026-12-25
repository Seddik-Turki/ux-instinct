from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-134')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()
src=src.replace(" if not intent(text):return [],'',False,[]",r''' # Disambiguate a person as recipient and an editable record as a single item.
 if has(r'(?:make|build|design|create|implement) (?:a |an |the )?(?:[\w-]+ ){0,3}(?:app|workspace|newsroom|journal|desk|planner|editor)',text):
  text=re.sub(r'\band message (?:the |my |our )?(?:other |fellow )?(?:hikers|volunteers|travelers|riders|collaborators|members|participants|authors|reviewers|contributors|teammates|editors|organizers|students|colleagues)\b','and chat with teammates',text)
  text=re.sub(r'\bedit (?:the )?article text and chat\b','revise the article and chat',text)
  text=re.sub(r'\bfor each batch (?=edit (?:the )?(?:name|title|quantity|instructions|notes)\b)','for each record ',text)
 if not intent(text):return [],'',False,[]''')
src=src.replace("fields=r'instructions?|synopsis", "fields=r'stage directions|subtitles?|instructions?|synopsis")
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.24 candidate',b'2.17.25 candidate')
from check import cases as transfer
assert 'test_editor_recipients.py' not in data
data['test_editor_recipients.py']=('''import unittest
from package import route
class Transfer(unittest.TestCase):
 def test_focus(self):
  for want,q in '''+repr(transfer)+''':
   with self.subTest(q=q):
    h=route.guidance(q,True)
    self.assertEqual('focused field' in h and 'sent message' in h,want)
''').encode()
dest='UX-Instinct-v2.17.25-candidate.zip'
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







