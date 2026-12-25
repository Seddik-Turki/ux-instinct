import unittest
from package import route
class Layout(unittest.TestCase):
 def test_layout(self):
  q='Build Inkroom, a workspace for a small letterpress studio. The team has three print jobs called Tide Pool, Paper Kite and Night Garden. For each job they edit the title, quantity and production notes and chat about the proof. Show an illustrated print preview for each job, a paper and ink cost breakdown based on the quantity and the total price. Include a connection switch for working offline and a queue of outgoing messages. Populate the jobs with different artwork, production notes and conversations. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.'
  h=route.guidance(q,True)
  self.assertLessEqual(len(h),1450)
  for s in ['click Send at its center','scripts parse','short heights','native number inputs','source-checked','isolate native history']:
   self.assertIn(s,h)
  self.assertNotIn('scripts parse',route.guidance(q.replace('standalone HTML','React'),True))
  self.assertNotIn('click Send at its center',route.guidance('Build an office workspace. Edit the title and project notes and chat about them.',True))
