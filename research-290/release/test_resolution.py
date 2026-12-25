import unittest
from package import route
class Drafts(unittest.TestCase):
 def test_local(self):
  q='Build a dispatch desk to revise a visitor briefing and message a guide. Include an offline switch. Use localStorage as the simulated backend. Return standalone HTML.'
  for suffix in ['', ' Include a tide chart.']:
   h=route.guidance(q+suffix,True)
   self.assertIn('Save keeps both. Reopen chosen version.',h)
   self.assertLessEqual(len(h),1450)
   if suffix:self.assertIn('chart axes',h)
  for suffix in [' No storage.', ' Single tab only.']:
   self.assertNotIn('Save keeps both',route.guidance(q+suffix,True))
