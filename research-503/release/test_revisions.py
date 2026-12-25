import unittest
from package import route
class Revisions(unittest.TestCase):
 def test_distinct(self):
  q='Build a 3D design editor. Set each wing angle by dragging it'
  r=route.guidance(q+' and chat with a technician.',True)
  self.assertIn('distinct names for storage and projection',r)
  self.assertIn('Never revive superseded drafts',r)
  self.assertIn('Keep competing drafts',r)
  self.assertNotIn('superseded drafts',route.guidance(q,True))
