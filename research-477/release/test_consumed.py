from package import route
import unittest
class Consumed(unittest.TestCase):
 def test_clear(self):
  q='Build a 3D design tool. Drag a wing about its hinge and set its angle in degrees. Edit a proposal and notes. Save and restore earlier editions of both texts. Include team chat. Use localStorage.'
  for suffix in [' Return one standalone HTML file.', ' Return a self-contained HTML document.']:
   h=route.guidance(q+suffix,True)
   for token in ['Use IIFE','Test tab content','Clear sent draft on same rev','Keep later edits','Avoid edge-on starts','Bind Send click','Arrow keys','Local Undo only','replay restore then typing']:
    self.assertIn(token,h)
   self.assertLessEqual(len(h),1450)
  for other in [q,'Build a static HTML page.',q+' Use ES modules in a standalone HTML file.']:
   self.assertNotIn('Clear sent draft on same rev',route.guidance(other,True) or '')
