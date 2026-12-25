from package import route
import unittest,itertools
class ComposerButton(unittest.TestCase):
 def test_mixed(self):
  q='Build a 3D workbench. Drag a vane around its shaft. Set the angle in degrees. Edit notes and a script. Save and restore earlier versions of the writing. Use localStorage. '
  for flags in itertools.product((False,True),repeat=3):
   s=q+'Include team chat. '+''.join(t for t,b in zip(['Offline outbox. ','File attachments. ','Threaded replies. '],flags) if b)
   h=route.guidance(s,True)
   for term in ['Bind Send click','restored Send','Enter','IME','Local Undo only','Arrow keys','BOTH texts','Send once','postMessage']:
    self.assertIn(term,h)
   self.assertLessEqual(len(h),1450)
  self.assertNotIn('Bind Send click',route.guidance(q,True))
