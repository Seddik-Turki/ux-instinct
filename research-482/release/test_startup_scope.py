from package import route
import unittest
class Scope(unittest.TestCase):
 def test_local(self):
  q='Build a 3D design tool. Drag each panel on its hinge and set its angle in degrees. Edit a proposal and notes. Save and restore earlier editions of both texts. Include team chat. Use localStorage.'
  for suffix in [' Return one standalone HTML file.', ' Return a self-contained HTML document.']:
   s=route.guidance(q+suffix,True)
   for t in ['Use IIFE','Check startup','Avoid edge-on starts','Bind Send click','Local Undo only','BOTH texts']:
    self.assertIn(t,s)
   self.assertLessEqual(len(s),1450)
  for suffix in ['', ' Standalone HTML using ES modules.', ' Standalone HTML with global functions.', ' Standalone HTML with inline handlers.',' Standalone HTML. No IIFE.']:
   self.assertNotIn('Use IIFE',route.guidance(q+suffix,True))
  self.assertNotIn('Use IIFE',route.guidance('Create a standalone HTML checkout form.',True) or '')
