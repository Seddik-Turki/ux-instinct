import unittest
from package import route
class RevisionCheck(unittest.TestCase):
 def cue(self,tail):
  return route.guidance('Build an offline team chat with '+tail+' in localStorage.',True) or ''
 def test_positive(self):
  for tail in ['shared drafts','two tabs that sync drafts','shared drafts with private messages','two tabs where drafts are private but synced across tabs','two tabs that sync private drafts']:
   c=self.cue(tail)
   self.assertIn('matching pointer press',c,tail)
   self.assertIn('keyboard activation separately',c)
   self.assertLessEqual(len(c),1450)
 def test_negative(self):
  for tail in ['no shared drafts','two tabs with private drafts','two tabs where drafts stay local to each tab','multiple tabs but do not sync drafts','cross-tab reading without draft sharing','two tabs with drafts that are independent per tab','shared drafts but no Send button','shared drafts and keyboard-only sending','shared drafts but send on pointerdown','shared drafts but send the current draft on click']:
   self.assertNotIn('between press and click',self.cue(tail),tail)
 def test_without_shared_context(self):
  self.assertNotIn('matching pointer press',self.cue('a conversation list'))

