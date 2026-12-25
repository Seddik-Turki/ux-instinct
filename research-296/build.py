from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-292').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='2a9bfaa322c29bc1f002b99eb538141c2f8341b2057ff896a57360c4b19c84a9'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.68 candidate',b'2.17.69 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 def change(a,b):
  global s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 a="  if has(r'chats?|chatrooms?|messaging|messengers?|conversations?|team channels?|direct messages?|group dms?|message composer',text) and not has("
 change(a,r"""  exchange=r'exchang(?:e|ing) (?:(?:private|direct|team|short) )?messages with'
  mutual=has(exchange,text) and not has(r'(?:never|cannot|not|disable|without|preview|read|view|avoid|prevent|no) (?:allowing |let \w+ )?'+exchange,text)
  if (mutual or has(r'chats?|chatrooms?|messaging|messengers?|conversations?|team channels?|direct messages?|group dms?|message composer',text)) and not has(""")
 a=' # Limit the match to the objects of an edit action, within one clause.'
 change(a,r""" # Keep a separate messaging action out of the writing clause.
 text=re.sub(r'\band (?:exchange|exchanging) (?:(?:private|direct|team|short) )?messages with\b','and chat with',text)
 # A blurb is prose. Require it as the direct object, excluding artwork, links and settings.
 copy=r'(?:(?:back[- ]cover|(?:dust[- ])?jacket|cover) (?:copy|text|blurbs?)|(?:book )?blurbs?)'
 owner=r"(?:(?:the|an?|our|their|its|each|your) )?(?:(?:book|title|novel|edition|volume|publication|work)[’']s )?"
 for m in re.finditer(r'\b(?:edit(?:ing|able)?|revis(?:e|ing)|writ(?:e|ing)|draft(?:ing)?|update|rewrite) '+owner+copy+r'(?=$|[.,;!?]| (?:and|or|with|for|while|in|alongside|on|using)\b)',text):
  if not re.search(r'\b(?:how to|never|do not|cannot|without|prevent|avoid|disable|not allowed to|no|can.t)(?: \w+){0,2} $',text[:m.start()]):return True
"""+a)
 data[k]=s.encode()
data['test_copy.py']=b"""from package import route
import unittest
class Publication(unittest.TestCase):
 def test_copy(self):
  for verb in ['edit the jacket copy','rewrite the book blurb','revise the back-cover text','edit the synopsis']:
   q='Build a print desk. Staff can '+verb+' and exchange messages with the artist. Include an offline switch. Use localStorage. Return standalone HTML.'
   self.assertIn('Fresh tab opens choice.',route.guidance(q,True))
   for bad in ['edit the jacket copy font','edit the cover image','never edit the blurb','edit the release date']:
    self.assertNotIn('Fresh tab opens choice.',route.guidance(q.replace(verb,bad),True))
"""
dest=Path('UX-Instinct-v2.17.69-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
