import unittest
from package import route
class Editors(unittest.TestCase):
 def test_history(self):
  q='Build Inkroom, a workspace for a small letterpress studio. The team has three print jobs called Tide Pool, Paper Kite and Night Garden. For each job they edit the title, quantity and production notes and chat about the proof. Show an illustrated print preview for each job, a paper and ink cost breakdown based on the quantity and the total price. Include a connection switch for working offline and a queue of outgoing messages. Populate the jobs with different artwork, production notes and conversations. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),1450)
  for s in ['compositionend','320px','addEventListener','one titled srcdoc iframe each','Tab order','browser Undo','shortcuts separately','never use contentDocument']:
   self.assertIn(s,h)
  for v in [q+' No iframes.',q+' Use a rich-text editor.',q+' Use Tiptap.',q+' Use contenteditable.',q.replace('standalone HTML','React')]:
   self.assertNotIn('srcdoc iframe',route.guidance(v,True))
