from package import route
import unittest
class Ownership(unittest.TestCase):
 def test_local(self):
  base='Build a 3D workbench. Drag a vane around its shaft. Set the angle in degrees. '
  for extra in ['','Include team chat.','Edit notes and a script. Save and restore earlier versions of the writing. Include team chat and an offline outbox with file attachments and threaded replies.']:
   prefix=base+extra
   h=route.guidance(prefix+' Use localStorage.',True)
   self.assertIn('Local Undo only. Preserve remote edits or stop.',h)
   self.assertLessEqual(len(h),1450)
   for negative in ['',' Single-tab only. Use localStorage.', ' Do not use localStorage.']:
    self.assertNotIn('Preserve remote edits or stop.',route.guidance(prefix+negative,True) or '')
