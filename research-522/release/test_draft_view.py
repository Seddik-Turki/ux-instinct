from package import route
import unittest
class DraftView(unittest.TestCase):
 def test_reflow(self):
  for q in ['Build a team chat with shared drafts across tabs.', 'Build a messaging app for a studio.']:
   hint=route.guidance(q,True)
   self.assertIn('Scroll draft to end only if already there',hint)
   self.assertLessEqual(len(hint),1450)
