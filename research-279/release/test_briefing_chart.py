from package import route
import unittest
class Briefing(unittest.TestCase):
 def test_chart(self):
  q='Create a dispatch desk. Revise the visitor briefing and message the guide. Include a tide chart and offline switch. Use localStorage as the simulated backend.'
  h=route.guidance(q,True)
  for part in ['focused field','chart','Queue once','Save only changed fields']:self.assertIn(part,h)
  self.assertLessEqual(len(h),1450)
  self.assertNotIn('focused field',route.guidance(q.replace('briefing','briefing title'),True))
 def test_report(self):
  self.assertFalse(route.guidance('Write a report about chat in a booking app.',True))
