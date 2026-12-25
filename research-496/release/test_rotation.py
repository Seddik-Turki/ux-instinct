import unittest
from package import route
class Angular(unittest.TestCase):
 def test_hinge(self):
  for action in ['rotate parts','swivel the doors','turn each vane about its shaft','rotate the leaves around the post']:
   q='Build a 3D design editor. Let designers '+action+', edit notes and chat with suppliers. Include threaded replies, attachments and an offline switch.'
   h=route.guidance(q,True)
   for k in ['fixed pivot','remote Send','queue commit','reply IDs','real file picker','signed angle','Escape','redo']:
    self.assertIn(k,h)
   self.assertLessEqual(len(h),1450)
 def test_orbit(self):
  for action in ['rotate the camera around the post','rotate the model for inspection','drag to orbit','rotate around the pivot','turn off shadows','rotate parts automatically','do not rotate parts','never let users turn the blades']:
   self.assertNotIn('signed angle',route.guidance('Build a 3D viewer. Users '+action+'.',True))
 def test_variants(self):
  for ok in ['change the angle of each hinged panel','turn the upper vane about its axle','drag the free end of the arm to rotate it','rotate both blades']:
   self.assertIn('signed angle',route.guidance('Build a 3D editor. Users '+ok+' and chat with a designer.',True))
  for no in ['turn panels on and off','turn the handles off','drag a camera to adjust its angle','turn off the panel','change the angle of the camera']:
   self.assertNotIn('signed angle',route.guidance('Build a 3D viewer. Users '+no+'.',True))
 def test_renderer_and_send(self):
  q='Build a 3D editor. Rotate the doors on their hinges and edit notes.'
  a=route.angular_checks({'manipulation'},[])
  self.assertIn('uniform precision',a)
  self.assertNotIn('single-line chat',a)
  for flags in [[],['--files','--thread']]:
   b=route.angular_checks({'manipulation','chat','outbox'},flags)
   self.assertLessEqual(len(b),route.LIMIT)
   self.assertIn('Enter and Send separately',b)
   self.assertIn('multiline and IME',b)

 def test_combined_history(self):
  for m in [{'chat'},{'chat','outbox'}]:
   for d in [[],['--thread','--files']]:
    h=route.angular_checks(m,d)
    self.assertLessEqual(len(h),route.LIMIT)
    for term in ['SVG IDs','srcdoc iframe','postMessage source','signed angle','Enter and Send separately']:
     self.assertIn(term,h)
  self.assertNotIn('srcdoc',route.angular_checks({'manipulation'},[]))

 def test_alternative_phrasing(self):
  for phrase in ['tilt each slat around its axle','drag doors on their hinges','turn either panel about its hinge','set each wing angle by dragging it']:
   h=route.guidance('Build a 3D editor. Users '+phrase+' and chat with our designer.',True)
   for term in ['signed angle','Bind Send clicks directly','SVG IDs']:
    self.assertIn(term,h)
  for phrase in ['rotate automatically','do not drag the arm around its hinge','drag the camera around the door','turn either panel off','show blades rotating automatically around the spindle']:
   self.assertFalse(route.angular_edit(phrase))

 def test_axle_modifiers(self):
  for phrase in ['tilt each slat around its own long axle','tilt the louvers about their horizontal axes','drag the arm around a central pin','pivot each shutter on its side hinge','tilting each vane about its longitudinal axis']:
   h=route.guidance('Build a 3D editor. Allow '+phrase+' and chat with a designer.',True)
   self.assertIn('signed angle',h)
   self.assertIn('Bind Send clicks',h)
  for phrase in ['tilt the camera around its own long axle','tilt the slats automatically','tilt the slats around their axes automatically','do not tilt the louvers around their hinges','tilt the viewport around a central axis','rotate a map around a local axis','pan the view over a hinged door']:
   self.assertFalse(route.angular_edit(phrase),phrase)

 def test_hardware_and_simulation(self):
  for p in ['allow each flap to rotate about a fixed pin','adjusting the angle of a single vane','twist the fins about their shafts','the user tilts each louvre along its axis with a drag']:
   self.assertTrue(route.angular_edit(p),p)
  for p in ['animate the slats turning about a hinge','video of users tilting each slat around its axle','tilt the view along its axis with a drag','tilt each slat about its axle when the simulation starts']:
   self.assertFalse(route.angular_edit(p),p)
