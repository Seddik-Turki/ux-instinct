from pathlib import Path
import zipfile,json,sys,subprocess
from matrix import cases,run,load
from validation import examples
prev=Path('../research-154')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
src=data['package/route.py'].decode()

def patch(a,b):
 global src
 assert src.count(a)==1,(a,src.count(a))
 src=src.replace(a,b)
patch('read|view|show|display|scale|send|chat|see|browse','read|view|show|display|scale|send|chat|and message|see|browse')
patch('review text|description|entry text','review text|descriptions?|(?:wall|exhibit|museum) labels?|(?:campaign|project|creative|design|client) briefs?|(?:editorial|campaign|program|marketing|product|ad) copy|findings|runbooks?|playbooks?|entry text')
patch('edit(?:able|ing)?|revis(?:e|ing)|writ(?:e|ing)|update|rewrite) ', 'edit(?:able|ing|s)?|revis(?:e|es|ing)|writ(?:e|es|ing)|draft(?:s|ing)?|update|rewrite) ')
patch('(?:title|name|label|tags?|color|font|length|count|layout|style|metadata)', '(?:titles?|names?|labels?|tags?|colou?rs?|fonts?|length|count|layout|style|metadata)')
a=src.index("  if not ids and re.search(r'\\bchatting with")
b=src.index("  if not ids:return ''",a)
src=src[:a]+'''  if not set(ids)&{'chat','outbox'} and writing_with_chat(msg,['chat']):
   # Re-run the normal router for an explicit conversation with a recipient.
   normalized=re.sub(r'\\bchatting (?:with|in)\\b','chat with',msg,flags=re.I)
   normalized=re.sub(r'\\bmessage (?=(?:the|my|our|their|a|an) [\\w-]+\\b)','chat with ',normalized,flags=re.I)
   if normalized!=msg:
    other=plan(normalized)
    if set(other[0])&{'chat','outbox'}:ids,_,scene,detail=other

'''+src[b:]
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=src.encode()
for n in ['README.md','INSTALL.md']:
 data[n]=data[n].replace(b'2.17.29 candidate',b'2.17.30 candidate')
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
dest='UX-Instinct-v2.17.30-candidate.zip'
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







