from package import route
import unittest
class Visual(unittest.TestCase):
 def test_chat(self):
  for q in ['Build a team chat with shared drafts across tabs.','Build a messaging app for a studio.']:
   s=route.guidance(q,True)
   self.assertIn('Compare the same phone view',s)
   self.assertLessEqual(len(s),1450)
   if 'shared drafts' in q:
    for term in ['Never revive A.', 'Tab switch alone','keyboard activation separately']:self.assertIn(term,s)
 def test_scope(self):
  for q in ['Build a 3D product viewer.','Document an existing messaging app.','Build a static poster.','Implement backend message storage.']:
   self.assertNotIn('Compare the same phone view',route.guidance(q,True) or '')
