from package import route
import unittest,itertools
class Camera(unittest.TestCase):
 def test_camera(self):
  base='Build a 3D design tool. Drag a panel about its hinge to set the tilt angle in degrees. '
  cue='Avoid edge-on starts'
  for flags in itertools.product((False,True),repeat=3):
   q=base+'Edit notes and a proposal. Save and restore earlier editions of both texts. Use localStorage and team chat. '+''.join(t for t,b in zip(['Offline outbox. ','File attachments. ','Threaded replies. '],flags) if b)
   h=route.guidance(q,True)
   for t in [cue,'Bind Send click','Local Undo only','BOTH texts','Arrow keys','Escape','Send once','Reopen both','postMessage']:
    self.assertIn(t,h)
   self.assertLessEqual(len(h),1450)
  self.assertIn(cue,route.guidance(base,True))
  for special in ['Use a fixed camera.','Keep the initial framing.','Start in side view.','The camera must remain locked.','Use top-down view.']:
   self.assertNotIn(cue,route.guidance(base+special,True))
  for q in ['Build a text editor with team chat.','Create a static photo of solar panels.','Implement a backend logging library.']:
   self.assertNotIn(cue,route.guidance(q,True) or '')
