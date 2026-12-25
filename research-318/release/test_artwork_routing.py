import unittest
from package import route
class Artwork(unittest.TestCase):
 def test_art_in_product(self):
  core='Build an exhibition planner for a museum. Curators rewrite wall labels and chat with installers. '
  for art in ['Give each exhibit an illustration of its sculpture.', 'Include a small illustration of the fish.', 'Each exhibit has an illustration of the costume.']:
   prompt=core+art+' Include a gallery location, a connection switch for working offline and an outbox. Use localStorage. Return standalone HTML.'
   with self.subTest(art=art):
    hint=route.guidance(prompt,True)
    self.assertIn('focused field',hint)
    self.assertIn('queued/sent/failed',hint)
    self.assertNotIn('gallery',route.plan(prompt)[0])
    self.assertLessEqual(len(hint),1450)
 def test_distinct_gallery(self):
  self.assertIn('gallery',route.plan('Build a museum photo gallery with thumbnails. Include the gallery location.')[0])
 def test_art_as_deliverable(self):
  for verb in ['Build','Create','Draw']:
   q=verb+' an illustration of a product where people edit articles and chat with clients.'
   self.assertNotIn('focused field',route.guidance(q,True))
