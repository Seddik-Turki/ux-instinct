import unittest
from package import route
class Formatting(unittest.TestCase):
 def test_format(self):
  q='Build a 3D film studio. Drag boxes across the floor and chat with the producer. Offline switch. '
  for suffix in ['Code-only reply.', 'In your final reply give the file.', 'Reply with a single fenced HTML block.']:
   self.assertNotIn('--thread',route.plan(q+suffix)[3])
   self.assertIn('screen axes',route.guidance(q+suffix,True))
   for word in ['quoted replies','threaded chat','a reply button']:
    self.assertIn('--thread',route.plan(q+'Include '+word+'. '+suffix)[3])
