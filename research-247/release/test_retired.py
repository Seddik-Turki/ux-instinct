import unittest
from package import route
class Retired(unittest.TestCase):
 def test_late_blur(self):
  q='Build Playbill Lane, the production desk of a small puppet theatre. Its upcoming shows are Lanterns, Paper Moon and The Whale. For each show, the producer can revise the synopsis and chat with the stage manager. Include a cast sheet, performance dates, running time, a list of props and original poster art for each show. Add an offline switch. Populate everything with believable material. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project.\n'
  h=route.guidance(q,True)
  self.assertIn('Ignore blur saves from retired inputs.',h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('retired inputs',route.guidance('Make a 3D sofa configurator.',True))
