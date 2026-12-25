import unittest
from package import route
class Draw(unittest.TestCase):
 def test_prefix(self):
  h=route.guidance('Build a 3D exhibit. Tilt both panels by dragging their edges. Include a chat with a curator.',True)
  self.assertIn('Prefix SVG IDs and JS helpers',h)
  self.assertIn('uniform precision',h)
  self.assertNotIn('JS helpers',route.guidance('Build a standalone chat room.',True))
