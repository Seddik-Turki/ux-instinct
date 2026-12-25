import unittest
from package import route
q='Build Cuehouse, a workspace for a small theater company. It has two productions, Moon Hotel and Glass Garden. Each production has a rehearsal notes document editor with autosave, word count and saved versions, alongside its own cast chat with a Send button. Include believable notes and chat history. Use a textarea for the notes body and another for the message composer. Include an Online / Offline switch. Messages queue until the connection returns. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
class StorageEvents(unittest.TestCase):
 def test_protect(self):
  for v in [q,q.replace('standalone',''),q.replace('saved versions','revision history')]:
   h=route.guidance(v,True)
   for phrase in ['nonempty drafts','storage events','pointerdown','keyboard activation','unique ID','stable room ID','Keep newer revisions','before blur']:
    self.assertIn(phrase,h)
   self.assertLessEqual(len(h),1450)
 def test_unrelated(self):
  for v in ['Build a landing page','Build a chat feed',q.replace('localStorage','sessionStorage')]:
   self.assertNotIn('nonempty drafts',route.guidance(v,True))
