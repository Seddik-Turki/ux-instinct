import unittest
from package import route
class RestoreQueue(unittest.TestCase):
 def test_history_chat(self):
  q='Build an editorial desk with an editable wall label, editable catalogue essay, version history to save and restore editions and team chat per entry. Use localStorage. Return standalone HTML.'
  s=route.guidance(q,True)
  for t in ['BOTH texts','durable enqueue','type B','Prefix SVG IDs','empty history','Test startup']:self.assertIn(t,s)
  self.assertLessEqual(len(s),route.LIMIT)
  self.assertNotIn('durable enqueue',route.guidance('Create a static gallery of framed paintings.',True))
