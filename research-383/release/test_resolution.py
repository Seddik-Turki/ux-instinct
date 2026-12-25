import unittest
from package import route
class Drafts(unittest.TestCase):
 def test_local(self):
  q='Build a dispatch desk to revise a visitor briefing and message a guide. Include an offline switch. Use localStorage as the simulated backend. Return standalone HTML.'
  for suffix in ['', ' Include a tide chart.']:
   h=route.guidance(q+suffix,True)
   self.assertIn('Save keeps both. Persist chosen ID even unchanged. Fresh tab opens choice.',h)
   self.assertLessEqual(len(h),1450)
   if suffix:self.assertIn('chart axes',h)
  for suffix in [' No storage.', ' Single tab only.']:
   self.assertNotIn('Save keeps both',route.guidance(q+suffix,True))

 def test_festival(self):
  q="Create Marigold, a workspace for the producer of a short film festival. Tonight's screenings are Glass Orchard, Copper Sky and Last Ferry. For each screening the producer can edit the stage announcement and chat privately with its host. Include a poster illustration for each film, a running order with start times, venue details, a list of credits and an offline switch. Use localStorage as the simulated backend and invent all sample data. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project."
  self.assertIn('Fresh tab opens choice.',route.guidance(q,True))
  self.assertNotIn('Fresh tab opens choice.',route.guidance(q+' No storage.',True))
