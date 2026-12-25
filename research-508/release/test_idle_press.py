import unittest
from package import route
class HeldPress(unittest.TestCase):
 def test_normal(self):
  for q in ['Build a team chat with shared drafts across tabs.', 'Create a messaging app for a hotel with synced drafts.']:
   cue=route.guidance(q,True) or ''
   for part in ['matching pointer press','Tab switch alone','outside release','keyboard activation separately','Never revive A.']:self.assertIn(part,cue,q)
   self.assertLessEqual(len(cue),1450)
 def test_override(self):
  for term in ['Cancel Send on blur','Abort on losing focus','Focus loss cancels Send','Cancel on tab switch','Cancel pending activation when switching tabs','Stop when hidden','Keyboard-only','No Send button']:
   cue=route.guidance('Build a team chat with shared drafts. '+term+'.',True) or ''
   self.assertNotIn('Tab switch alone',cue,term)
 def test_other(self):
  for q in ['Build a team chat with no shared drafts.','Build a bill payment form.','Build a messenger.','Write documentation for a shared drafts chat.']:
   self.assertNotIn('Tab switch alone',route.guidance(q,True) or '',q)
