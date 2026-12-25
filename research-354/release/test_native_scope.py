import unittest
from package import route
class Native(unittest.TestCase):
 def test_scope(self):
  q='Build Folklore, a podcast production workspace for two episodes, Night Ferry and Last Orchard. Producers write show notes and chat with the team on each episode. Include a word count, autosave, a Send button and an Online / Offline switch. Queue outgoing messages while offline. Populate both episodes with realistic material. Use one textarea for show notes and another for the message composer. Use localStorage as the simulated backend. Return a complete standalone HTML file in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
  for x in [q,q.replace('standalone','single-file')]:
   h=route.guidance(x,True)
   for word in ['source-checked postMessage','never contentDocument','Redo both','titled srcdoc iframe','Tab order','Exclude IME','Queue once']:
    self.assertIn(word,h)
   self.assertLessEqual(len(h),1450)
  for x in [q.replace('standalone',''),q.replace('textarea','input'),q+' No iframes.',q+' No embedded content.',q+' Use contenteditable.',q+' Use a Shadow DOM.','Build a chat with a textarea in standalone HTML.']:
   self.assertNotIn("srcdoc iframe",route.guidance(x,True))
