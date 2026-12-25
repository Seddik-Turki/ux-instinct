import unittest
from package import route
class FocusedHistory(unittest.TestCase):
 def test_scoped(self):
  q='Build Cuehouse, a workspace for a small theater company. It has two productions, Moon Hotel and Glass Garden. Each production has a rehearsal notes document editor with autosave, word count and saved versions, alongside its own cast chat with a Send button. Include believable notes and chat history. Use a textarea for the notes body and another for the message composer. Include an Online / Offline switch. Messages queue until the connection returns. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
  h=route.guidance(q,True)
  for text in ('focused field','empty history','selections','composition','sent drafts'):
   self.assertIn(text,h)
  self.assertNotIn('focused field per room',route.guidance(q))
  self.assertNotIn('focused field per room',route.guidance('Build a chat app with a message queue.',True))
