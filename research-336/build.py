from pathlib import Path
import hashlib,zipfile
base=Path('../research-334')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='cbe72674329afc04e2a11fcb2c77ca72da122ac21ba2d73883df79c1ee52dd27'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.80 candidate',b'2.17.81 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a="  if has(r'quoted?|quotations?|threaded|replies|reply',text):detail.append('--thread')"
 assert s.count(a)==1
 s=s.replace(a,r"""  # Output formatting can mention a reply without requiring threaded chat.
  conversation=re.sub(r'\b(?:(?:a |the |your )?(?:code|html|json|text)[- ]only reply|(?:in|for) (?:your|the) (?:final )?reply|reply (?:only )?(?:with|in) (?:a |one |just )?(?:single )?(?:fenced )?(?:code|html|json|markdown|the file))\b',' ',text)
  if has(r'quoted?|quotations?|threaded|replies|reply',conversation):detail.append('--thread')""")
 data[k]=s.encode()
data['test_reply_scope.py']=b"""import unittest
from package import route
class Formatting(unittest.TestCase):
 def test_format(self):
  q='Build a 3D film studio. Drag boxes across the floor and chat with the producer. Offline switch. '
  for suffix in ['Code-only reply.', 'In your final reply give the file.', 'Reply with a single fenced HTML block.']:
   self.assertNotIn('--thread',route.plan(q+suffix)[3])
   self.assertIn('screen axes',route.guidance(q+suffix,True))
   for word in ['quoted replies','threaded chat','a reply button']:
    self.assertIn('--thread',route.plan(q+'Include '+word+'. '+suffix)[3])
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('334','336').replace('333','334'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.81-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
