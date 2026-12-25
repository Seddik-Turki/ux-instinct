import unittest
from package import route
q='Build Cuehouse, a workspace for a small theater company. It has two productions, Moon Hotel and Glass Garden. Each production has a rehearsal notes document editor with autosave, word count and saved versions, alongside its own cast chat with a Send button. Include believable notes and chat history. Use a textarea for the notes body and another for the message composer. Include an Online / Offline switch. Messages queue until the connection returns. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
class History(unittest.TestCase):
 def test_restore(self):
  for msg in [q,q.replace("standalone",""),q.replace("localStorage","local storage")]:
   body=route.guidance(msg,True)
   for token in ["Preview versions","Archive current notes","one undoable edit","untouched chat","IME preedit","addEventListener","fresh tab","keyboard activation"]:
    self.assertIn(token,body)
   self.assertLessEqual(len(body),1450)
 def test_exclusions(self):
  for suffix in ["Preview only.","Read-only versions.","No restore.","Do not allow restoring.","Without rollback.","Never restore.","Exclude restore.","Versions for viewing only."]:
   self.assertNotIn("Archive current notes",route.guidance(q+" "+suffix,True))
  self.assertNotIn("Archive current notes",route.guidance(q.replace("localStorage","sessionStorage"),True))
  self.assertNotIn("Archive current notes",route.guidance(q,False))
