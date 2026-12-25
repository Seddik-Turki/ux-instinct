import unittest
from package import route
class DraftChoice(unittest.TestCase):
 def test_reopen(self):
  q="Build Waxwing, a record label's release desk for three upcoming albums called Glass Harbor, Soft Static and Low Orbit. Each album needs original sleeve artwork, an artist, a catalog number, a release date and a tracklist with durations. The label team can change the track order, revise the liner notes and chat with the artist. Populate the catalog, notes and conversations with realistic material. Include an offline switch and a message outbox. Use localStorage as the simulated backend. Return one complete standalone HTML file inline in a single fenced HTML block. No external resources or web access. Use only this synthetic project."
  h=route.guidance(q,True)
  self.assertIn('both drafts selectable',h)
  self.assertLessEqual(len(h),1450)
  for term in ('No persistence','Do not store drafts','Single tab only','No outbox','Session only','Never save drafts','No storage'):
   self.assertNotIn('both drafts selectable',route.guidance(q+' '+term,True),term)
