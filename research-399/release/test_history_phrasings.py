import unittest
from package import route
q='Build Cuehouse, a workspace for a small theater company. It has two productions, Moon Hotel and Glass Garden. Each production has a rehearsal notes document editor with autosave, word count and saved versions, alongside its own cast chat with a Send button. Include believable notes and chat history. Use a textarea for the notes body and another for the message composer. Include an Online / Offline switch. Messages queue until the connection returns. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
class VersionRouting(unittest.TestCase):
 def test_positive(self):
  for phrase in ('edit history','earlier drafts','previous versions','revision history','past drafts','dated history','saved revisions','past versions'):
   self.assertIn('Archive current notes',route.guidance(q.replace('saved versions',phrase),True))
 def test_read_only(self):
  for sentence in ('Do not add a restore button.','History is for reference only.','The versions are immutable and cannot be restored.','Only allow previewing older versions.'):
   self.assertNotIn('Archive current notes',route.guidance(q+' '+sentence,True))
