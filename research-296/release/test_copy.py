from package import route
import unittest
class Publication(unittest.TestCase):
 def test_copy(self):
  for verb in ['edit the jacket copy','rewrite the book blurb','revise the back-cover text','edit the synopsis']:
   q='Build a print desk. Staff can '+verb+' and exchange messages with the artist. Include an offline switch. Use localStorage. Return standalone HTML.'
   self.assertIn('Fresh tab opens choice.',route.guidance(q,True))
   for bad in ['edit the jacket copy font','edit the cover image','never edit the blurb','edit the release date']:
    self.assertNotIn('Fresh tab opens choice.',route.guidance(q.replace(verb,bad),True))
