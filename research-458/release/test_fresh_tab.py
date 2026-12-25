import unittest
from package import route
class FreshTab(unittest.TestCase):
 def test_fresh(self):
  q='Build Cuehouse, a workspace for a small theater company. It has two productions, Moon Hotel and Glass Garden. Each production has a rehearsal notes document editor with autosave, word count and saved versions, alongside its own cast chat with a Send button. Include believable notes and chat history. Use a textarea for the notes body and another for the message composer. Include an Online / Offline switch. Messages queue until the connection returns. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
  for v in (q,q.replace('standalone','')):
   text=route.guidance(v,True)
   self.assertIn('stable room ID',text)
   self.assertIn('fresh tab',text)
   self.assertIn('never session or tab ID',text)
   self.assertLessEqual(len(text),1450)
  self.assertNotIn('stable room ID',route.guidance(q.replace('localStorage','sessionStorage'),True))
