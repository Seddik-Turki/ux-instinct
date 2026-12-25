import unittest
from package import route
class Height(unittest.TestCase):
 def test_active(self):
  for q in ['Build a team chat with shared drafts across tabs.', 'Build a messaging app for a studio.']:
   msg=route.guidance(q,True)
   for phrase in ['680x360','last draft line','Reserve composer row','Scroll draft to end only if already there','jump button clear','4.5:1']:self.assertIn(phrase,msg)
   self.assertLessEqual(len(msg),1450)
 def test_skip(self):
  for q in ['Document an existing messaging app.', 'Create a poster.', 'Build a cart with bulk actions.', 'Implement backend message storage.']:
   self.assertNotIn('Reserve composer row',route.guidance(q,True) or '')
