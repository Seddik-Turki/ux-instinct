from pathlib import Path
s=Path('../research-336/build.py').read_text()
s=s[:s.index(' a=')]+r''' a="  if has(r'quoted?|quotations?|threaded|replies|reply',text):detail.append('--thread')"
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
''' +s[s.index('for f in base'):]
Path('build.py').write_text(s.replace('336','339').replace('333','336').replace('332','333').replace('2.17.80','2.17.81').replace('2.17.79','2.17.80').replace('bf9e5652150fbcef8f4cebcb5504d55aaaa42c842651494f03a807e554e3c7b5','cbe72674329afc04e2a11fcb2c77ca72da122ac21ba2d73883df79c1ee52dd27'))
