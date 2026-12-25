from cases import *
import zipfile
prev=Path('../research-184')
with zipfile.ZipFile(next(prev.glob('UX*.zip'))) as z:data={n:z.read(n) for n in z.namelist()}
s=data['package/route.py'].decode()
def patch(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
patch("  if re.search(rf'\\b(?:{fields})",r"""  # Require an edited essay itself. A title, link, assignment or review of it is a different object.
  if re.match(r'(?:(?:a|an|the|our|their|its|each) )?(?:[\w-]+ ){0,3}essays?(?:$|,| (?:and|or)\b)',clause.strip()) and not has(r'of|about|on|to|in|from|links?|comments?|messages?|filters?|order|price|filename',clause.split('essay',1)[0]):return True
  if re.search(rf'\b(?:{fields})""")
patch("edit (?:the )?summary|write (?:a )?tutorial", "edit (?:the )?summary|write (?:a )?tutorial|(?:write|draft|edit|update) (?:an? |the )?essay")
patch("items=r'(?:tracks?|segments?|slides?", "items=r'(?:tracks?|segments?|(?:short )?films?|screenings?|slides?")
patch("status|tracking|number|history|settings?|automatically", "status|tracking|number|history|settings?|confirmation|details?|receipts?|requests?|forms?|purchases?|titles?|automatically")
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=s.encode()
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.38 candidate',b'2.17.39 candidate')
data['test_programme.py']=('''import unittest
from package import route
class Programme(unittest.TestCase):
 def test_activation(self):
  for q,e,k in '''+repr([(q,e,k) for _,q,e,k in cases()])+''':
   with self.subTest(prompt=q):
    h=route.guidance(q,True)
    self.assertEqual(('both drafts selectable' in h,'Alt+Up/Down' in h),(e,k))
    self.assertLessEqual(len(h),1450)
''').encode()
dest='UX-Instinct-v2.17.39-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
a=load(184)
b=load(187)
for i in [108,113,114,119,122,128,139,167,173,177,186]:
 q=Path('../research-'+str(i)+'/brief.txt').read_text().strip()
 h=b.guidance(q,True)
 if i!=186:assert h==a.guidance(q,True),i
 else:
  print(i,len(h))
  Path('revised.txt').write_text(h)
