import unittest
from package import route
class Identity(unittest.TestCase):
 def test_revision(self):
  q='Build Cuehouse, a workspace for a small theater company. It has two productions, Moon Hotel and Glass Garden. Each production has a rehearsal notes document editor with autosave, word count and saved versions, alongside its own cast chat with a Send button. Include believable notes and chat history. Use a textarea for the notes body and another for the message composer. Include an Online / Offline switch. Messages queue until the connection returns. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
  for brief in [q,q.replace('standalone','')]:
   h=route.guidance(brief,True)
   for msg in ['compositionend','visible draft revision','keyboard activation','pointerdown','newer revisions','unique ID']:
    self.assertIn(msg,h)
   self.assertLessEqual(len(h),1450)
  self.assertNotIn('pointerdown',route.guidance(q.replace('localStorage','sessionStorage'),True))
