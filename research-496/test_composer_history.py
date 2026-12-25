import unittest
from package import route
class ComposerHistory(unittest.TestCase):
 def test_context(self):
  for tail in ['shared drafts','two tabs that sync drafts','shared drafts with private messages','no shared drafts','read-only shared drafts','shared drafts but no sending','shared drafts without undo','shared drafts with undo send','shared drafts but keep native history','private drafts','shared drafts but no send button']:
   c=route.guidance('Build an offline team chat with '+tail+' in localStorage.',True) or ''
   self.assertEqual('Never revive A.' in c,tail in ['shared drafts','two tabs that sync drafts','shared drafts with private messages'],tail)
   self.assertLessEqual(len(c),1450)
   if 'Never revive A.' in c:self.assertIn('matching pointer press',c)
