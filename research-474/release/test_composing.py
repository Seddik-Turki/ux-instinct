import unittest
from package import route
class Composing(unittest.TestCase):
 def test_shared(self):
  _,s=route.render(['chat'],False)
  for term in ['IME replacement','Keep focus','identical text','Undo twice','same revision']:
   self.assertIn(term,s)
  self.assertLessEqual(len(s),1450)
 def test_specificity(self):
  for key in ['editor','media','navigation','manipulation']:
   self.assertNotIn('IME replacement',route.render([key],True)[1])
  for keys in [['chat','editor'],['media','manipulation','chat'],['chat','navigation']]:
   self.assertLessEqual(len(route.render(keys,True)[1]),1450)
