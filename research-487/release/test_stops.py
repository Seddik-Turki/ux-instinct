import unittest
from package import route
class Stops(unittest.TestCase):
 def test_stop(self):
  q='Build a 3D design editor. Set each wing angle by dragging it and chat with a technician. Include offline sending, threaded replies and attachments.'
  hint=route.guidance(q,True)
  self.assertIn('keep raw drag total',hint)
  self.assertIn('projected axle',hint)
  self.assertIn('remote Send',hint)
  self.assertLessEqual(len(hint),route.LIMIT)
  self.assertNotIn('raw drag total',route.guidance('Create a chat room with scheduled delivery and a stop button.',True))
