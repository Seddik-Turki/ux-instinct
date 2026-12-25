import unittest
from package import route
class Precision(unittest.TestCase):
 def test_scope(self):
  q='Build a 3D workbench. Drag a vane around its shaft. Set the angle in degrees.'
  for extra in ['', ' Edit the label and script. Save and restore earlier versions of the writing.']:
   h=route.guidance(q+extra+' Include team chat with threaded replies, file attachments and an offline outbox.',True)
   self.assertIn('4px/degree',h)
   self.assertIn('Avoid direct frame reads',h)
   self.assertLessEqual(len(h),1450)
   if extra:self.assertIn('replay restore then typing',h)
  for request in ['Build a 3D viewer. Orbit a static sculpture.', 'Build a messaging app. Shift-click to select messages.', 'Build a volume slider.']:
   self.assertNotIn('4px/degree',route.guidance(request,True))
