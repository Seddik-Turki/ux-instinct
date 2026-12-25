import unittest
from package import route
class Early(unittest.TestCase):
 def test_submit(self):
  for q in ['Build Playbill Lane, the production desk of a small puppet theatre. Its upcoming shows are Lanterns, Paper Moon and The Whale. For each show, the producer can revise the synopsis and chat with the stage manager. Include a cast sheet, performance dates, running time, a list of props and original poster art for each show. Add an offline switch. Populate everything with believable material. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.\n', "Build Side B, a record label's workspace for preparing three vinyl releases called Sundial, Night Ferry and Static Bloom. For each release the producer can edit the liner notes and chat with the mastering engineer. Include original cover artwork, a track list grouped by side with durations, pressing details, credits and a release calendar. Add an offline switch. Populate everything with believable material. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.\n"]:
   h=route.guidance(q,True)
   self.assertIn('Queue before await. Focus before await.',h)
   self.assertIn('Ignore blur saves from retired inputs.',h)
   self.assertLessEqual(len(h),1450)
   self.assertNotIn('Queue before await.',route.guidance(q.replace('localStorage','a server'),True))
