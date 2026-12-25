import unittest
from package import route
class Place(unittest.TestCase):
 def test_selection(self):
  q='Build a copy desk with three articles. Each has an editable manuscript and private chat with its author. Switch stories and edit the manuscript. Include offline mode. Use localStorage. Return a standalone HTML file.'
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),route.LIMIT)
  self.assertIn('Keep selection and scroll.',h)
  self.assertIn('Skip hidden resize.',h)
  self.assertIn('remote Send',h)
  self.assertNotIn('Skip hidden resize.',route.guidance('Build a public gallery of articles with no editing.',True))
