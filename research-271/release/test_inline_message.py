import unittest
from package import route
class Messaging(unittest.TestCase):
 def test_messaging(self):
  q='Build Signal Room, a team chat for a late-night radio station. The two conversations are Studio and Booth. Include a realistic exchange already underway, a textarea composer with a Send button, and an Online / Offline switch. Messages queue until the connection returns. Use localStorage as the simulated backend. Return a complete standalone HTML file inline in one fenced HTML block. No external resources or web access. Use only this synthetic project.'
  h=route.guidance(q,True)
  for cue in ('new tab','only on conflict','cancel adopts','intentional repeats','preedit'):
   self.assertIn(cue,h)
  self.assertIn("checks ",route.guidance(q))
  self.assertNotIn("old session ID",route.guidance("Build a 3D room planner. Drag furniture across the floor.",True))
