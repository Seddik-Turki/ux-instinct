import unittest
from package import route
class Badge(unittest.TestCase):
 def test_badge(self):
  h=route.guidance('Build a 3D stage planner. Drag props around the floor and orbit the camera. Include an inventory of objects with live coordinates.',True)
  self.assertIn('Move hit areas too',h)
  self.assertNotIn('Move hit areas too',route.guidance('Build a product gallery with thumbnails.',True))
