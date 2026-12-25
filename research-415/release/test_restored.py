import unittest
from package import route
class Restore(unittest.TestCase):
 def test_reload(self):
  q='Build a 3D design editor. Set each wing angle by dragging it and chat with a technician. Include offline sending, threaded replies and attachments.'
  cue=route.guidance(q,True)
  self.assertIn('unchanged restored drafts',cue)
  self.assertIn('Check startup',cue)
  self.assertNotIn('restored drafts',route.guidance(q.split(' and chat')[0],True))
  self.assertLessEqual(len(route.angular_checks({'chat','outbox'},['--files','--thread'])),route.LIMIT)
